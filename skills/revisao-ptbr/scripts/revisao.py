"""Ferramentas da skill revisao-ptbr. A varredura só levanta achados: quem decide é a leitura
(ver SKILL.md). Nada aqui corrige sozinho; "aplicar" e "anotar" só executam emendas aprovadas.

Uso:
  python revisao.py varrer ARQUIVO... [--vocab LISTA.txt]... [--saida PASTA]
  python revisao.py texto ARQUIVO [--de N] [--ate M]
  python revisao.py aplicar ORIGINAL EMENDAS.json --saida COPIA       (.md .txt .html .docx)
  python revisao.py anotar PROVA.pdf EMENDAS.json --saida PROVA-ANOTADA.pdf
  python revisao.py testar

Formato de EMENDAS.json: lista de objetos
  {"de": "a nível de", "para": "em nível de", "trecho": "texto em volta que só existe uma vez",
   "tipo": "emenda" | "consulta", "pergunta": "...", "regra": "...", "pagina": 37,
   "ocorrencia": 2, "protegido": true}
"trecho" isola o lugar (se faltar, "de" precisa ser único). "protegido" autoriza mexer em item
travado (número, unidade, link, marca); sem ele, a prova recusa a gravação.
"""
import argparse
import bisect
import csv
import json
import re
import sys
import tempfile
import unicodedata
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
DIC_BASE = SKILL / "dic" / "pt_BR"
DOMAIN_VOCAB = SKILL / "dic" / "vocabulario-dominio.txt"
WORD_RULES = SKILL / "regras" / "palavras.tsv"
PATTERN_RULES = SKILL / "regras" / "padroes.tsv"

L = "A-Za-zÀ-ÖØ-öø-ÿ"
TOKEN = re.compile(rf"[{L}]+(?:-[{L}]+)*")
# Spans that are never scanned nor edited. Same idea as aplica-ortografia.py.
MASK = re.compile(
    r"https?://[^\s)\]>]+|www\.[^\s)\]>]+|doi:\s*10\.\S+|\b10\.\d{4,9}/\S+"
    r"|[\w.+-]+@[\w-]+\.[\w.]+|`[^`\n]*`|<!--.*?-->|[A-Za-z]:[\\/][^\s\"']+"
    r"|\b[\w.-]+\.(?:md|py|json|tsv|html|png|jpg|pdf|docx|ase|idml)\b",
    re.S,
)
# Locked items: their form changes only with "protegido": true in the emenda.
LOCKED = re.compile(r"\d+(?:[.,]\d+)*(?:\s?(?:%|µ?[A-Za-z]{1,3}\b))?|https?://\S+|\b10\.\d{4,9}/\S+|[\w-]+[®™]")
EN_STOP = set("the of and with to is are was were by from this that these those after on at an or it its "
              "which their has have had be been we our into than using".split())
CLITICS = set("se me te lhe lhes o a os as lo la los las no na nos nas vos".split())
LATIN_OK = set("et al in vitro vivo apud ibid idem op cit sic etc vs".split())
ABBREV_OK = set("art arts fig figs cap caps pp ed eds vol vols inc jr dr dra drs dras sr sra prof profa obs "
                "aprox máx mín".split())
# Elements that form compounds: only after one of these can "w1 w2" be a split spelling of "w1-w2".
PREFIXES = set("pós pré pró anti auto contra extra infra intra micro macro mini multi neo semi sobre sub super "
               "supra ultra hiper hipo bio co re não mal bem peri trans inter pseudo tele".split())
FUNCTION_WORDS = set("a o as os um uma uns umas de da do das dos em na no nas nos por para pela pelo pelas pelos "
                     "com sem sob sobre entre até e ou mas que se como quando onde porque quem qual quais este "
                     "esta estes estas esse essa esses essas isso isto aquele aquela ele ela eles elas não sim "
                     "mais menos muito muitos muita muitas todo toda todos todas cada outro outra outros outras "
                     "ao aos à às num numa seu sua seus suas".split())
ROMAN = re.compile(r"^[IVXLCDM]+$")
QUOTED = re.compile(r"[\"“]([^\"”\n]{12,})[\"”]")
ACCENTS = {"a": "áâãà", "e": "éê", "i": "í", "o": "óôõ", "u": "úü", "c": "ç"}
ALPHA = "abcdefghijklmnopqrstuvwxyzáâãàéêíóôõúüç-"
PARA_SEP = " "
FIELDS = ["arquivo", "local", "regra", "categoria", "tipo", "achado", "sugestao", "nota", "fonte", "contexto"]


class Fail(Exception):
    pass


def strip_marks(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn")


def norm_key(w):
    return strip_marks(w.lower()).replace("-", "")


def load_list(path):
    words = set()
    if Path(path).exists():
        for line in Path(path).read_text(encoding="utf-8").splitlines():
            w = line.split("#", 1)[0].strip()
            if w:
                words.add(w.lower())
    return words


def read_tsv(path):
    with Path(path).open(encoding="utf-8", newline="") as f:
        rows = [r for r in csv.reader(f, delimiter="\t", quoting=csv.QUOTE_NONE)]
    head = rows[0]
    return [dict(zip(head, r + [""] * (len(head) - len(r))))
            for r in rows[1:] if r and r[0].strip() and not r[0].startswith("#")]


def load_word_rules():
    return {r["forma"].lower(): r for r in read_tsv(WORD_RULES)}


def load_pattern_rules():
    rules = []
    for r in read_tsv(PATTERN_RULES):
        r["rx"] = re.compile(r["regex"], re.I if "i" in r["flags"] else 0)
        rules.append(r)
    return rules


class Speller:
    """VERO (LibreOffice, pt-BR pós-Acordo) via spylls, mais o vocabulário do domínio e do livro."""

    def __init__(self, vocab=()):
        from spylls.hunspell import Dictionary
        self.d = Dictionary.from_files(str(DIC_BASE))
        self.vocab = set(vocab) | LATIN_OK | ABBREV_OK
        self.cache = {}

    def ok(self, word):
        if word.lower() in self.vocab:
            return True
        if word not in self.cache:
            self.cache[word] = self._check(word)
        return self.cache[word]

    def _check(self, word):
        if self.d.lookup(word):
            return True
        parts = word.split("-")
        if len(parts) > 1 and any(p.lower() in CLITICS for p in parts[1:]):
            verb = parts[0]  # aplicá-lo, trata-se, far-se-á: check the verb, rebuilding r/s/z
            base = strip_marks(verb)
            return any(self.d.lookup(v) for v in (verb, base + "r", base + "s", base + "z"))
        return False


@dataclass
class Seg:
    file: str
    loc: str
    text: str
    line: int = 0
    foreign: bool = False
    tokens: list = field(default_factory=list)

    def where(self, offset):
        if self.line:
            return f"l. {self.line + self.text.count(chr(10), 0, offset)}"
        return self.loc


def finding(file, loc, rule, cat, kind, found, sug, note, src, ctx):
    return dict(zip(FIELDS, [file, loc, rule, cat, kind, found, sug, note, src, ctx]))


def is_sigla(t):
    return sum(c.isupper() for c in t) >= 2 and not ROMAN.match(t)


def context(text, s, e, width=45):
    a, b = max(0, s - width), min(len(text), e + width)
    out = ("…" if a else "") + text[a:s] + "[" + text[s:e] + "]" + text[e:b] + ("…" if b < len(text) else "")
    return out.replace("\n", " ")


# ---------------------------------------------------------------- reading


def text_segments(name, text):
    segs, buf, start = [], [], 1
    for n, line in enumerate(text.splitlines() + [""], 1):
        if line.strip():
            if not buf:
                start = n
            buf.append(line)
        elif buf:
            segs.append(Seg(name, f"l. {start}", "\n".join(buf), line=start))
            buf = []
    return segs


class _HTML(HTMLParser):
    BLOCK = set("p div li h1 h2 h3 h4 h5 h6 tr td th br section article blockquote figcaption caption "
                "dt dd header footer".split())

    def __init__(self):
        super().__init__()
        self.out, self.skip = [], 0

    def handle_starttag(self, tag, attrs):
        self.skip += tag in ("script", "style")
        if tag in self.BLOCK:
            self.out.append("\n\n")

    def handle_endtag(self, tag):
        self.skip -= tag in ("script", "style")
        if tag in self.BLOCK:
            self.out.append("\n\n")

    def handle_data(self, data):
        if not self.skip:
            self.out.append(data)


def html_text(html):
    p = _HTML()
    p.feed(html)
    return re.sub(r"\n{3,}", "\n\n", "".join(p.out))


def docx_paragraphs(doc):
    # ponytail: body and tables only; headers, footers and footnotes are not read yet.
    seen = set()

    def walk(container):
        for block in container.iter_inner_content():
            if hasattr(block, "rows"):
                for row in block.rows:
                    for cell in row.cells:
                        if id(cell._tc) not in seen:
                            seen.add(id(cell._tc))
                            yield from walk(cell)
            else:
                yield block

    yield from walk(doc)


HYPHEN_END = re.compile(rf"([{L}]+(?:-[{L}]+)*)-$")
SOFT_HYPHEN = "­"
NEXT_WORD = re.compile(rf"(-?)([{L}]+)")


def join_lines(lines, speller, findings, name, loc, soft=False):
    """Join PDF lines, undoing automatic hyphenation and checking the hyphen of compounds (Base XX).
    soft=True: the page marks automatic hyphenation with U+00AD, so a visible '-' at line end is real."""
    out = lines[0]
    for nxt in lines[1:]:
        if out.rstrip().endswith(SOFT_HYPHEN):  # InDesign's discretionary hyphen: same word, join
            out = out.rstrip()[:-1] + nxt.lstrip()
            continue
        m, n = HYPHEN_END.search(out.rstrip()), NEXT_WORD.match(nxt.lstrip())
        if not (m and n):
            out = out.rstrip() + " " + nxt.strip()
            continue
        head, repeated, tail = m.group(1), n.group(1), n.group(2)
        base, rest = out.rstrip()[:-1], nxt.lstrip()[n.end():]
        last = head.split("-")[-1]
        if soft or (speller.ok(head + "-" + tail) and not speller.ok(head + tail)):
            if not repeated:
                findings.append(finding(name, loc, "TRANSLINEACAO", "translineação", "ERRO", f"{last}-|{tail}",
                                        f"{last}-|-{tail}",
                                        "Quebra no hífen de palavra composta: repetir o hífen no início da linha.",
                                        "Acordo de 1990, Base XX, 6º", (base[-40:] + "-|" + nxt.strip()[:40])))
            out = base + "-" + tail + rest
        else:
            out = base + tail + rest
    return out


def pdf_segments(path, speller, findings):
    import pymupdf
    segs = []
    with pymupdf.open(path) as doc:
        soft = any(SOFT_HYPHEN in page.get_text() for page in doc)  # decided per document, not per page
        for pno, page in enumerate(doc, 1):
            loc = f"p. {page.get_label() or pno}"
            pending, blocks = [], page.get_text("dict")["blocks"]
            for block in blocks:
                lines = ["".join(s["text"] for s in ln["spans"]) for ln in block.get("lines", [])]
                pending += [x for x in lines if x.strip()]
                # InDesign often exports one block per line: keep a block open while it ends hyphenated.
                if pending and not pending[-1].rstrip().endswith(("-", SOFT_HYPHEN)):
                    segs.append(Seg(path.name, loc, join_lines(pending, speller, findings, path.name, loc, soft)))
                    pending = []
            if pending:
                # ponytail: hyphenation across pages is not joined.
                segs.append(Seg(path.name, loc, join_lines(pending, speller, findings, path.name, loc, soft)))
    return segs


def read_segments(path, speller=None, findings=None):
    path, findings = Path(path), findings if findings is not None else []
    ext = path.suffix.lower()
    if ext in (".md", ".txt"):
        return text_segments(path.name, path.read_text(encoding="utf-8", errors="replace"))
    if ext in (".html", ".htm"):
        return text_segments(path.name, html_text(path.read_text(encoding="utf-8", errors="replace")))
    if ext == ".docx":
        from docx import Document
        paras = [p.text for p in docx_paragraphs(Document(str(path)))]
        return [Seg(path.name, f"§{i}", t) for i, t in enumerate(paras, 1) if t.strip()]
    if ext == ".pdf":
        return pdf_segments(path, speller or Speller(load_list(DOMAIN_VOCAB)), findings)
    raise Fail(f"formato não suportado: {path.name}")


# ---------------------------------------------------------------- scanning


def masked(text):
    spans = [(m.start(), m.end()) for m in MASK.finditer(text)]
    # A quotation in another language keeps its own spelling and numbers ("1.5 cm" in an English quote).
    spans += [(m.start(), m.end()) for m in QUOTED.finditer(text)
              if sum(w.lower() in EN_STOP for w in TOKEN.findall(m.group(1))) >= 2]
    return sorted(spans)


def inside(spans, pos):
    i = bisect.bisect_right(spans, (pos, float("inf"))) - 1
    return i >= 0 and spans[i][0] <= pos < spans[i][1]


def is_foreign(tokens, speller):
    words = [t for t in tokens if len(t) >= 3 and not t.isupper()]
    if len(words) < 4:
        return False
    en = sum(t.lower() in EN_STOP for t in tokens)
    unknown = sum(not speller.ok(t) for t in words)
    return (en >= 2 and en >= 0.08 * len(tokens)) or unknown >= 0.5 * len(words)


def sentence_start(text, pos):
    j = pos - 1
    while j >= 0 and text[j] in " \t\"“”‘’'([":
        j -= 1
    return j < 0 or text[j] in ".!?:;\n#*-•>|–—·"


def match_case(original, suggestion):
    if original.isupper() and len(original) > 1:
        return suggestion.upper()
    if original[:1].isupper():
        return suggestion[:1].upper() + suggestion[1:]
    return suggestion


def accent_variants(word):
    base = strip_marks(word.lower())
    pos = [i for i, ch in enumerate(base) if ch in ACCENTS]
    one = [base[:i] + alt + base[i + 1:] for i in pos for alt in ACCENTS[base[i]]]
    two = [base[:i] + a + base[i + 1:j] + b + base[j + 1:]
           for x, i in enumerate(pos) for j in pos[x + 1:] for a in ACCENTS[base[i]] for b in ACCENTS[base[j]]]
    return [v for v in [base] + one if v != word.lower()], two


def edits1(w):
    splits = [(w[:i], w[i:]) for i in range(len(w) + 1)]
    return ({a + b[1:] for a, b in splits if b} | {a + b[1] + b[0] + b[2:] for a, b in splits if len(b) > 1}
            | {a + c + b[1:] for a, b in splits if b for c in ALPHA} | {a + c + b for a, b in splits for c in ALPHA})


def hint(low, sample, speller, corpus_known, counts_low, case_low):
    one, two = accent_variants(low)
    for v in one + two:
        if v in corpus_known:
            return f"acento? {v} (aparece {counts_low[v]}x no texto)"
    for v in one:
        if speller.ok(v):
            return f"acento? {v}"
    near = sorted(w for w in edits1(low) if w in corpus_known)
    if near:
        return "digitação? " + ", ".join(f"{w} ({counts_low[w]}x)" for w in near[:3])
    if sample[:1].isupper() and case_low[low] == 0:
        return "nome próprio ou marca? conferir grafia oficial"
    return "conferir: termo técnico (VOLP, DCB, TA), estrangeirismo ou erro"


def write_tsv(path, head, rows):
    def cell(x):
        return str(x).replace("\t", " ").replace("\n", " ")
    lines = ["\t".join(head)]
    lines += ["\t".join(cell(r.get(h, "")) for h in head) if isinstance(r, dict) else "\t".join(map(cell, r))
              for r in rows]
    Path(path).write_text("\n".join(lines) + "\n", encoding="utf-8")


def scan(paths, vocab_paths=(), out_dir="_revisao", quiet=False):
    vocab = load_list(DOMAIN_VOCAB)
    for v in vocab_paths:
        vocab |= load_list(v)
    speller = Speller(vocab)
    word_rules, pattern_rules = load_word_rules(), load_pattern_rules()
    findings, segs = [], []
    for p in paths:
        segs += read_segments(p, speller, findings)

    counts, first_seen, bigrams = Counter(), defaultdict(list), Counter()
    case_mid, case_low, defined = Counter(), Counter(), set()
    foreign_rows = []
    for seg in segs:
        spans = masked(seg.text)
        toks = [m for m in TOKEN.finditer(seg.text) if not inside(spans, m.start())]
        seg.foreign = is_foreign([m.group() for m in toks], speller)
        for r in pattern_rules:
            if seg.foreign and r["escopo"] != "todas":
                continue
            for m in r["rx"].finditer(seg.text):
                if inside(spans, m.start()):
                    continue
                sug = m.expand(r["sugestao"]) if "\\" in r["sugestao"] else r["sugestao"]
                findings.append(finding(seg.file, seg.where(m.start()), r["id"], r["categoria"], r["tipo"],
                                        m.group(), sug, r["nota"], r["fonte"], context(seg.text, m.start(), m.end())))
        if seg.foreign:
            foreign_rows.append([seg.file, seg.loc, seg.text[:100]])
            continue
        # A sigla counts as defined when it appears as "(SIGLA)" or right before "(Expansão".
        defined |= set(re.findall(rf"\(\s*([{L}]*[A-Z][{L}]*[A-Z][{L}]*)s?\s*\)", seg.text))
        defined |= set(re.findall(rf"\b([{L}]*[A-Z][{L}]*[A-Z][{L}]*)\s*\(\s*[{L}][a-zà-ÿ]{{2,}}", seg.text))
        prev = None
        for m in toks:
            t, low = m.group(), m.group().lower()
            counts[t] += 1
            if len(first_seen[low]) < 3:
                first_seen[low].append(f"{seg.file} {seg.where(m.start())}")
            if low in word_rules:
                r = word_rules[low]
                findings.append(finding(seg.file, seg.where(m.start()), "PALAVRA", r["categoria"], r["tipo"], t,
                                        match_case(t, r["sugestao"]), r["nota"], r["fonte"],
                                        context(seg.text, m.start(), m.end())))
            if low not in FUNCTION_WORDS:
                if t[:1].isupper() and t[1:].islower():
                    case_mid[low] += not sentence_start(seg.text, m.start())
                elif t.islower():
                    case_low[low] += 1
            if prev is not None and seg.text[prev.end():m.start()] == " ":
                bigrams[(prev.group().lower(), low)] += 1
            prev = m
        seg.tokens = [(m.group(), m.start()) for m in toks]

    counts_low = Counter()
    for t, n in counts.items():
        counts_low[t.lower()] += n
    corpus_known = {w for w in counts_low if speller.ok(w)}
    first_ctx = {}
    for seg in segs:
        if seg.foreign:
            continue
        for t, s in seg.tokens:
            first_ctx.setdefault(t.lower(), context(seg.text, s, s + len(t)))

    samples, sigla_like = {}, set()
    for t in counts:
        samples.setdefault(t.lower(), t)
        if is_sigla(t):
            sigla_like.add(t.lower())
    unknown = []
    for low, n in counts_low.items():
        sample = samples[low]
        if low in word_rules or low in sigla_like or ROMAN.match(sample) or speller.ok(sample):
            continue
        unknown.append([low, n, hint(low, sample, speller, corpus_known, counts_low, case_low),
                        "; ".join(first_seen[low]), first_ctx.get(low, "")])
    unknown.sort(key=lambda r: (-r[1], r[0]))

    forms = defaultdict(Counter)
    for t, n in counts.items():
        if not is_sigla(t):
            forms[norm_key(t)][t.lower()] += n
    for (a, b), n in bigrams.items():
        k = norm_key(a) + norm_key(b)
        # "pós operatório" is a split "pós-operatório"; "com um" is not a split "comum".
        if k in forms and (a in PREFIXES or any("-" in f for f in forms[k])):
            forms[k][f"{a} {b}"] += n
    variants = []
    for k, c in forms.items():
        if len(c) < 2:
            continue
        if all(" " not in f and "-" not in f for f in c) and all(speller.ok(f) for f in c):
            continue  # differ only by accent and all valid (esta/está): the reading decides
        variants.append([k, " | ".join(f"{f} ({n}x)" for f, n in c.most_common()), sum(c.values())])
    variants.sort(key=lambda r: -r[2])

    def shouted(t):  # NÃO, PODE, LACUNA: an ordinary word in capitals for emphasis, not a sigla
        low = t.lower()
        return t.isupper() and speller.ok(low) and (len(t) >= 4 or strip_marks(low) != low)

    siglas = sorted(((t, n, "sim" if t in defined else "não", "; ".join(first_seen[t.lower()]))
                     for t, n in counts.items() if is_sigla(t) and not shouted(t)), key=lambda r: -r[1])
    caps = sorted(([w, case_mid[w], case_low[w], "; ".join(first_seen[w])]
                   for w in case_mid if case_mid[w] and case_low[w]), key=lambda r: -r[1])

    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    write_tsv(out / "achados.tsv", FIELDS, findings)
    write_tsv(out / "desconhecidas.tsv", ["palavra", "ocorrencias", "pista", "primeiros_locais", "contexto"], unknown)
    write_tsv(out / "variantes.tsv", ["chave", "formas", "total"], variants)
    write_tsv(out / "siglas.tsv", ["sigla", "ocorrencias", "definida_entre_parenteses", "primeiros_locais"], siglas)
    write_tsv(out / "maiusculas.tsv", ["palavra", "maiuscula_no_meio_da_frase", "minuscula", "primeiros_locais"], caps)
    write_tsv(out / "outra-lingua.tsv", ["arquivo", "local", "inicio"], foreign_rows)

    cats = Counter(f["categoria"] for f in findings)
    all_cats = sorted({r["categoria"] for r in pattern_rules} | {r["categoria"] for r in word_rules.values()}
                      | {"translineação"})
    result = {
        "segmentos": len(segs), "segmentos_outra_lingua": len(foreign_rows),
        "palavras": sum(counts.values()), "palavras_distintas": len(counts_low),
        "achados_por_categoria": {c: cats.get(c, 0) for c in all_cats},
        "desconhecidas": len(unknown), "familias_com_variantes": len(variants),
        "siglas": len(siglas), "siglas_sem_definicao": sum(1 for s in siglas if s[2] == "não"),
        "maiusculas_inconsistentes": len(caps), "saida": str(out.resolve()),
    }
    if not quiet:
        print(json.dumps(result, ensure_ascii=False, indent=1))
    return result, findings, unknown, variants


# ---------------------------------------------------------------- applying (with proof)


def find_all(text, sub):
    out, i = [], text.find(sub)
    while i >= 0:
        out.append(i)
        i = text.find(sub, i + 1)
    return out


def locate(text, item):
    de = item["de"]
    if not de:
        raise Fail("'de' vazio: para inserir, troque a palavra vizinha (ex.: 'pacientes' → 'pacientes,')")
    trecho = item.get("trecho") or de
    hits = find_all(text, trecho)
    if not hits:
        raise Fail(f"trecho não encontrado: {trecho[:60]!r}")
    k = item.get("ocorrencia")
    if len(hits) > 1 and not k:
        raise Fail(f"trecho aparece {len(hits)} vezes: {trecho[:60]!r}; dê um trecho maior ou 'ocorrencia'")
    if k and k > len(hits):
        raise Fail(f"'ocorrencia' {k} não existe (só {len(hits)}): {trecho[:60]!r}")
    inner = find_all(trecho, de)
    if len(inner) != 1:
        raise Fail(f"'de' precisa aparecer exatamente uma vez dentro do trecho: {de!r} em {trecho[:60]!r}")
    s = hits[(k or 1) - 1] + inner[0]
    return s, s + len(de)


def check_locked(before, after, edits):
    a, b = Counter(LOCKED.findall(before)), Counter(LOCKED.findall(after))
    allowed = " ".join(i["de"] + " " + i["para"] for i in edits if i.get("protegido"))
    bad = [t for t in (a - b) + (b - a) if t not in allowed]
    if bad:
        raise Fail(f"item travado mudou sem 'protegido': {bad[:5]}")


def apply_text(text, edits):
    located = sorted((*locate(text, i), i["para"], i["de"]) for i in edits)
    for x, y in zip(located, located[1:]):
        if y[0] < x[1]:
            raise Fail(f"emendas sobrepostas: {x[3]!r} e {y[3]!r}")
    out, last = [], 0
    for s, e, para, _ in located:
        out += [text[last:s], para]
        last = e
    out.append(text[last:])
    new = "".join(out)
    # Proof: undoing every edit at its new position must give back the original, byte for byte.
    back, last, shift = [], 0, 0
    for s, e, para, de in located:
        ns = s + shift
        back += [new[last:ns], de]
        last, shift = ns + len(para), shift + len(para) - (e - s)
    back.append(new[last:])
    if "".join(back) != text:
        raise Fail("prova falhou: o texto mudou além das emendas")
    check_locked(text, new, edits)
    return new


def run_spans(p):
    spans, pos = [], 0
    for item in p.iter_inner_content():
        for r in (item.runs if hasattr(item, "runs") else [item]):
            spans.append((pos, pos + len(r.text), r))
            pos += len(r.text)
    return spans


SAFE_RUN_TAGS = {"rPr", "t", "tab", "br", "lastRenderedPageBreak"}


def replace_in_runs(p, a, b, new):
    from lxml import etree
    spans = run_spans(p)
    if "".join(r.text for _, _, r in spans) != p.text:
        return False
    hit = [(s, e, r) for s, e, r in spans if s < b and e > a]
    if not hit or any(etree.QName(ch).localname not in SAFE_RUN_TAGS for _, _, r in hit for ch in r._r):
        return False
    if len({etree.tostring(r._r.rPr) if r._r.rPr is not None else b"" for _, _, r in hit}) > 1:
        return False  # mixed formatting (e.g. part in italics): leave it to a person
    s0, _, r0 = hit[0]
    sl, _, rl = hit[-1]
    if len(hit) == 1:
        r0.text = r0.text[:a - s0] + new + r0.text[b - s0:]
        return True
    keep_last = rl.text[b - sl:]
    r0.text = r0.text[:a - s0] + new
    for _, _, r in hit[1:-1]:
        r.text = ""
    rl.text = keep_last
    return True


def apply_docx(src, items, dst):
    from docx import Document
    doc = Document(str(src))
    paras = list(docx_paragraphs(doc))
    before = [p.text for p in paras]
    full = PARA_SEP.join(before)
    per_para = defaultdict(list)
    for item in items:
        s, e = locate(full, item)
        if PARA_SEP in full[s:e]:
            raise Fail(f"emenda atravessa parágrafos: {item['de'][:60]!r}")
        pi = full.count(PARA_SEP, 0, s)
        start = full.rfind(PARA_SEP, 0, s) + 1
        per_para[pi].append((s - start, e - start, item))
    expected, applied, commented = list(before), 0, 0
    for pi, lst in per_para.items():
        p = paras[pi]
        for a, b, item in sorted(lst, key=lambda x: -x[0]):  # right to left keeps offsets valid
            anchor = [r for s, e, r in run_spans(p) if s < b and e > a] or p.runs[:1]
            if item.get("tipo", "emenda") == "consulta":
                doc.add_comment(anchor, text="CONSULTA: " + item.get("pergunta", ""), author="Revisão", initials="RV")
                commented += 1
            elif replace_in_runs(p, a, b, item["para"]):
                expected[pi] = expected[pi][:a] + item["para"] + expected[pi][b:]
                applied += 1
            else:
                doc.add_comment(anchor, text=f"EMENDA NÃO APLICADA (formatação mista): {item['de']} → {item['para']}",
                                author="Revisão", initials="RV")
                commented += 1
    doc.save(str(dst))
    after = [p.text for p in docx_paragraphs(Document(str(dst)))]
    if after != expected:
        Path(dst).unlink()
        raise Fail("prova falhou no DOCX: o texto gravado difere do esperado (arquivo apagado)")
    check_locked(PARA_SEP.join(before), PARA_SEP.join(after),
                 [i for i in items if i.get("tipo", "emenda") == "emenda"])
    return applied, commented


def apply_cmd(src, emendas, dst):
    src, dst = Path(src), Path(dst)
    if src.resolve() == dst.resolve():
        raise Fail("a saída não pode ser o original: a revisão trabalha em cópia")
    items = json.loads(Path(emendas).read_text(encoding="utf-8"))
    ext = src.suffix.lower()
    if ext == ".docx":
        applied, commented = apply_docx(src, items, dst)
    elif ext in (".md", ".txt", ".html", ".htm"):
        edits = [i for i in items if i.get("tipo", "emenda") == "emenda"]
        dst.write_text(apply_text(src.read_text(encoding="utf-8"), edits), encoding="utf-8")
        applied, commented = len(edits), 0
    else:
        raise Fail(f"aplicar não aceita {ext}; para PDF use 'anotar'")
    print(f"aplicadas: {applied}; comentadas: {commented}; prova ok; gravado: {dst}")
    return applied, commented


def annotate_pdf(src, items, dst):
    import pymupdf
    doc = pymupdf.open(str(src))
    done, missing = 0, []
    for item in items:
        pages = [item["pagina"] - 1] if item.get("pagina") else range(len(doc))
        hits = []
        for pno in pages:
            page = doc[pno]
            rects = page.search_for(item["de"])
            if item.get("trecho") and len(rects) > 1:
                zone = page.search_for(item["trecho"])
                rects = [r for r in rects if any(r.intersects(z) for z in zone)] or rects
            hits += [(page, r) for r in rects]
        k = item.get("ocorrencia")
        if not hits or (len(hits) > 1 and not k) or (k and k > len(hits)):
            missing.append(item)
            continue
        page, rect = hits[(k or 1) - 1]
        kind = item.get("tipo", "emenda")
        msg = f"{item['de']} → {item['para']}" if kind == "emenda" else "CONSULTA: " + item.get("pergunta", "")
        if item.get("regra"):
            msg += "\n" + item["regra"]
        annot = page.add_highlight_annot(rect)
        annot.set_colors(stroke=(1, 0.85, 0) if kind == "emenda" else (0.4, 0.7, 1))
        annot.set_info(title="Revisão", content=msg)
        annot.update()
        done += 1
    doc.save(str(dst))
    doc.close()
    with pymupdf.open(str(dst)) as check:
        n = sum(1 for page in check for a in page.annots() if a.info.get("title") == "Revisão")
    if n != done:
        raise Fail(f"prova falhou: {done} anotações feitas, {n} gravadas")
    return done, missing


# ---------------------------------------------------------------- self-test


def selftest():
    fails = []
    for tsv in (WORD_RULES, PATTERN_RULES):  # an editor that eats a tab shifts every later column
        lines = tsv.read_text(encoding="utf-8").splitlines()
        fails += [f"{tsv.name} linha {i}: {ln.count(chr(9)) + 1} colunas, esperado {lines[0].count(chr(9)) + 1}"
                  for i, ln in enumerate(lines[1:], 2) if ln.strip() and ln.count("\t") != lines[0].count("\t")]
    speller = Speller(load_list(DOMAIN_VOCAB))
    patterns = load_pattern_rules()
    for r in patterns:
        if not r["exemplo_errado"] or not r["rx"].search(r["exemplo_errado"]):
            fails.append(f"padroes.tsv {r['id']}: não pega o exemplo errado")
        if r["exemplo_certo"] and r["rx"].search(r["exemplo_certo"]):
            fails.append(f"padroes.tsv {r['id']}: acusa o exemplo certo")
    words = load_word_rules()
    for low, r in words.items():
        for s in re.split(r"\s*/\s*", r["sugestao"]):
            if r["tipo"] == "ERRO" and s and " " not in s and not speller.ok(s):
                fails.append(f"palavras.tsv: sugestão {s!r} (de {low!r}) fora do dicionário e do vocabulário")
    for w in ("ideia", "heroico", "voo", "micro-ondas", "anti-inflamatório", "autoestima", "aplicá-lo",
              "trata-se", "fazê-lo", "contraindicação"):
        if not speller.ok(w):
            fails.append(f"dicionário recusou {w!r}")
    for w in ("idéia", "heróico", "vôo", "microondas", "auto-estima", "antiinflamatório", "contra-indicação"):
        if speller.ok(w):
            fails.append(f"dicionário aceitou {w!r}")

    text = "A nível de dose, 0,5 mL bastam. Os pacientes, que tinham edema, melhoraram. Ver https://x.org/a."
    edits = [{"de": "A nível de", "para": "Em termos de"},
             {"de": "melhoraram", "para": "melhoraram muito", "trecho": "edema, melhoraram"}]
    new = apply_text(text, edits)
    if new != "Em termos de dose, 0,5 mL bastam. Os pacientes, que tinham edema, melhoraram muito. Ver https://x.org/a.":
        fails.append("aplicar: resultado inesperado no texto")
    for bad, why in (([{"de": "0,5 mL", "para": "0,5 ml"}], "item travado sem 'protegido'"),
                     ([{"de": "pacientes", "para": "doentes", "trecho": "inexistente"}], "trecho inexistente"),
                     ([{"de": "a", "para": "b"}], "'de' ambíguo"),
                     ([{"de": "nível de dose", "para": "x"}, {"de": "de dose", "para": "y"}], "emendas sobrepostas")):
        try:
            apply_text(text, bad)
            fails.append(f"aplicar deixou passar: {why}")
        except Fail:
            pass
    if apply_text(text, [{"de": "0,5 mL", "para": "0,5 ml", "protegido": True}]).count("0,5 ml") != 1:
        fails.append("aplicar: 'protegido' não liberou o item travado")

    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        try:
            from docx import Document
            d = Document()
            p = d.add_paragraph()
            p.add_run("A aplicação ")
            p.add_run("intra-")
            p.add_run("dérmica foi feita a nível de derme.")
            q = d.add_paragraph()
            q.add_run("Texto em ")
            q.add_run("itál").italic = True
            q.add_run("ico misto.")
            d.add_paragraph("Os pacientes apresentaram edema.")
            d.save(str(tmp / "t.docx"))
            items = [{"de": "intra-dérmica", "para": "intradérmica"},
                     {"de": "a nível de", "para": "na"},
                     {"de": "itálico", "para": "itálicos"},
                     {"de": "edema", "tipo": "consulta", "pergunta": "edema ou eritema?"}]
            a, c = apply_docx(tmp / "t.docx", items, tmp / "t2.docx")
            got = [x.text for x in docx_paragraphs(Document(str(tmp / "t2.docx")))]
            if got != ["A aplicação intradérmica foi feita na derme.", "Texto em itálico misto.",
                       "Os pacientes apresentaram edema."] or (a, c) != (2, 2):
                fails.append(f"aplicar DOCX: {got} {(a, c)}")
        except Fail as e:
            fails.append(f"aplicar DOCX falhou: {e}")

        import pymupdf
        pdf = pymupdf.open()
        pg = pdf.new_page()
        pg.insert_text((72, 72), "O tratamento anti-\ninflamatório foi feito a nível de derme.\nO efeito micro-\n"
                                 "-ondas e a compli-\ncação foram descritos.")
        pdf.save(str(tmp / "p.pdf"))
        pdf.close()
        n, miss = annotate_pdf(tmp / "p.pdf", [{"de": "a nível de", "para": "na", "pagina": 1},
                                                {"de": "inexistente", "para": "x"}], tmp / "p2.pdf")
        if (n, len(miss)) != (1, 1):
            fails.append(f"anotar PDF: {n} feitas, {len(miss)} não achadas (esperado 1 e 1)")

        md = tmp / "t.md"
        md.write_text("# Título\n\nA idéia foi aplicada a nível de derme. A hialuronidase e a hialuronidaze.\n\n"
                      "O pós-operatório e o pós operatório. A sigla AH aparece sem definição; a CaHA e o "
                      "PMMA (polimetilmetacrilato) também. NÃO aplicar na Parte III.\n\n"
                      "Os tamanhos L e E diferem. É comum com um só ponto. O fabricante diz \"do not inject "
                      "within a 1.5 cm line of the border\" na bula.\n\n"
                      "Smith J, et al. The effect of fillers on the skin of patients with edema. "
                      "Dermatol Surg. 2020.\n", encoding="utf-8")
        res, found, unknown, variants = scan([md, tmp / "p.pdf"], out_dir=tmp / "out", quiet=True)
        achados = {(f["categoria"], f["achado"].lower()) for f in found}
        if not any(f["achado"].lower() == "idéia" for f in found):
            fails.append("varrer: não acusou 'idéia' pela lista de palavras")
        if not any("nível" in f["achado"].lower() for f in found):
            fails.append("varrer: não acusou 'a nível de'")
        if ("translineação", "anti-|inflamatório") not in achados:
            fails.append("varrer: não acusou a translineação de 'anti-|inflamatório'")
        if any(f["categoria"] == "translineação" and "ondas" in f["achado"] for f in found):
            fails.append("varrer: acusou 'micro-|-ondas', que já repete o hífen")
        if not any(u[0] == "hialuronidaze" and "hialuronidase" in u[2] for u in unknown):
            fails.append("varrer: 'hialuronidaze' sem a pista de digitação")
        if not any("pós-operatório" in v[1] and "pós operatório" in v[1] for v in variants):
            fails.append("varrer: não juntou 'pós-operatório' e 'pós operatório' nas variantes")
        if res["segmentos_outra_lingua"] != 1:
            fails.append(f"varrer: {res['segmentos_outra_lingua']} segmentos em outra língua (esperado 1)")
        if any(u[0] in ("compli", "cação") for u in unknown):
            fails.append("varrer: não desfez a hifenização automática do PDF")
        if any(u[0] == "caha" for u in unknown):
            fails.append("varrer: tratou a sigla 'CaHA' como palavra desconhecida")
        siglas = {r.split("\t")[0]: r.split("\t")[2] for r in
                  (tmp / "out" / "siglas.tsv").read_text(encoding="utf-8").splitlines()[1:]}
        if "III" in siglas or "NÃO" in siglas:
            fails.append("varrer: algarismo romano ou ênfase em caixa alta entrou como sigla")
        if siglas.get("PMMA") != "sim" or siglas.get("AH") != "não":
            fails.append(f"varrer: definição de sigla errada: {siglas}")
        if any(f["regra"] == "PALAVRA-DUPLA" for f in found):
            fails.append("varrer: acusou 'L e E' como palavra repetida")
        if any(f["regra"] == "DECIMAL-PONTO" for f in found):
            fails.append("varrer: acusou '1.5 cm' dentro de citação em inglês")
        if any("com um" in v[1] for v in variants):
            fails.append("varrer: juntou 'com um' e 'comum' como variantes")

    print("\n".join(fails) if fails else "", end="")
    print(f"\n{len(patterns)} padrões, {len(words)} palavras; " + ("FALHOU" if fails else "autoteste ok"))
    return not fails


# ---------------------------------------------------------------- cli


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    v = sub.add_parser("varrer")
    v.add_argument("arquivos", nargs="+")
    v.add_argument("--vocab", action="append", default=[])
    v.add_argument("--saida", default="_revisao")
    t = sub.add_parser("texto")
    t.add_argument("arquivo")
    t.add_argument("--de", type=int, default=1)
    t.add_argument("--ate", type=int, default=10 ** 9)
    a = sub.add_parser("aplicar")
    a.add_argument("original")
    a.add_argument("emendas")
    a.add_argument("--saida", required=True)
    n = sub.add_parser("anotar")
    n.add_argument("prova")
    n.add_argument("emendas")
    n.add_argument("--saida", required=True)
    sub.add_parser("testar")
    args = ap.parse_args()
    try:
        if args.cmd == "varrer":
            scan(args.arquivos, args.vocab, args.saida)
        elif args.cmd == "texto":
            for i, s in enumerate(read_segments(args.arquivo), 1):
                if args.de <= i <= args.ate:
                    print(f"[{i}] {s.loc} | {s.text}")
        elif args.cmd == "aplicar":
            apply_cmd(args.original, args.emendas, args.saida)
        elif args.cmd == "anotar":
            items = json.loads(Path(args.emendas).read_text(encoding="utf-8"))
            done, missing = annotate_pdf(args.prova, items, args.saida)
            print(f"anotadas: {done}; não localizadas: {len(missing)}; gravado: {args.saida}")
            for m in missing:
                print(f"  não localizada: {m['de']!r} (p. {m.get('pagina', '?')})")
        else:
            sys.exit(0 if selftest() else 1)
    except Fail as e:
        sys.exit(f"ERRO: {e}")


if __name__ == "__main__":
    main()
