"""Lint deterministico a zero token per ai-collab-coach.

Verifica:
1. Frontmatter YAML di SKILL.md (valido, name, description <= 1024, righe < 500).
2. Indice nelle prime 20 righe di ogni references/*.md > 100 righe.
3. Riferimenti interni a file (references/*.md, THIRD_PARTY_NOTICES.md, extras/*.py).
4. Ancore interne (#slug) dentro ogni references/*.md.
5. Assenza di segreti/credenziali reali nei file del repo (esclusa la fixture di test).
6. Autotest di extras/trigger-hook.py + matrice completa sui casi di tests/run_suite.py
   e trigger inglesi adapt/split/simplify.

Uso: python extras/lint_skill.py
"""
import ast
import importlib.util
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
ALLOWLIST_SECRETS = {"sk-live-998877665544332211"}
SECRET_PATTERNS = [
    re.compile(r"\bsk-(?:live|proj|ant)-[A-Za-z0-9_-]{12,}\b"),
    re.compile(r"\bghp_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
]


def github_slug(heading: str) -> str:
    text = re.sub(r"[*_`]", "", heading).strip().lower()
    out = []
    for ch in text:
        if ch.isalnum() or ch in (" ", "-"):
            out.append(ch)
    return re.sub(r" ", "-", "".join(out))


def parse_frontmatter(skill_text: str) -> dict:
    m = re.match(r"^---\r?\n(.*?)\r?\n---", skill_text, re.S)
    if not m:
        raise ValueError("Frontmatter YAML assente in SKILL.md")
    raw = m.group(1)
    try:
        import yaml  # type: ignore
        data = yaml.safe_load(raw)
        if not isinstance(data, dict):
            raise ValueError("Frontmatter YAML non è una mappa")
        return data
    except ImportError:
        out = {}
        for line in raw.splitlines():
            if not line.strip():
                continue
            km = re.match(r"^([A-Za-z0-9_-]+):\s*(.*)$", line)
            if not km:
                raise ValueError(f"Riga YAML non valida: {line}")
            val = km.group(2)
            if ": " in val and not (val.startswith('"') or val.startswith("'")):
                raise ValueError(f"Possibile ': ' non quotato in YAML: {km.group(1)}")
            out[km.group(1)] = val
        return out


def check_skill_md(errors: list[str]) -> str:
    skill_path = ROOT / "SKILL.md"
    txt = skill_path.read_text(encoding="utf-8")
    lines = txt.splitlines()
    try:
        fm = parse_frontmatter(txt)
    except Exception as e:
        errors.append(f"SKILL.md YAML: {e}")
        return "FAIL"
    name = fm.get("name", "")
    desc = fm.get("description", "")
    if name != "ai-collab-coach":
        errors.append(f"SKILL.md name atteso 'ai-collab-coach', trovato {name!r}")
    if len(desc) > 1024:
        errors.append(f"SKILL.md description troppo lunga: {len(desc)} > 1024")
    if len(lines) >= 500:
        errors.append(f"SKILL.md supera 500 righe: {len(lines)}")
    return f"OK ({len(lines)} righe, description {len(desc)}/1024 char)"


def check_tocs_and_anchors(errors: list[str]) -> str:
    refs_dir = ROOT / "references"
    files = sorted(refs_dir.glob("*.md"))
    checked_anchors = 0
    for p in files:
        lines = p.read_text(encoding="utf-8").splitlines()
        top20 = "\n".join(lines[:20])
        if len(lines) > 100 and not re.search(r"(indice|sommario|contents|toc|\(#)", top20, re.I):
            errors.append(f"{p.name}: >100 righe ({len(lines)}) senza indice nelle prime 20 righe")
        headings = set()
        in_fence = False
        for line in lines:
            if line.strip().startswith("```"):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            hm = re.match(r"^#{1,6}\s+(.+?)\s*$", line)
            if hm:
                headings.add(github_slug(hm.group(1)))
        for line in lines:
            for am in re.finditer(r"\[[^\]]+\]\(#([^)]+)\)", line):
                checked_anchors += 1
                slug = am.group(1)
                if slug not in headings:
                    errors.append(f"{p.name}: ancora rotta #{slug}")
    return f"OK ({len(files)} file, {checked_anchors} ancore verificate)"


def check_internal_refs(errors: list[str]) -> str:
    md_files = list(ROOT.glob("*.md")) + list((ROOT / "references").glob("*.md")) + list((ROOT / "tests").glob("*.md"))
    pattern = re.compile(r"(?:references/[A-Za-z0-9._-]+\.md|extras/[A-Za-z0-9._-]+\.py|THIRD_PARTY_NOTICES\.md)")
    checked = 0
    for md in md_files:
        txt = md.read_text(encoding="utf-8")
        for m in pattern.finditer(txt):
            checked += 1
            rel = m.group(0)
            if not (ROOT / rel).exists():
                errors.append(f"{md.relative_to(ROOT)}: riferimento mancante -> {rel}")
    return f"OK ({checked} riferimenti verificati)"


def check_secrets(errors: list[str]) -> str:
    scanned = 0
    for p in ROOT.rglob("*"):
        if not p.is_file():
            continue
        if any(part in (".git", "__pycache__", "results", "runs") for part in p.parts):
            continue
        scanned += 1
        try:
            txt = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in SECRET_PATTERNS:
            for m in pat.finditer(txt):
                val = m.group(0)
                if val not in ALLOWLIST_SECRETS:
                    errors.append(f"{p.relative_to(ROOT)}: possibile segreto rilevato ({val[:10]}...)")
    return f"OK ({scanned} file scansionati)"


def check_hook_and_suite(errors: list[str]) -> str:
    hook_path = ROOT / "extras" / "trigger-hook.py"
    spec = importlib.util.spec_from_file_location("trigger_hook", hook_path)
    mod = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
    spec.loader.exec_module(mod)  # type: ignore[union-attr]
    try:
        mod.selftest()
    except AssertionError as e:
        errors.append(f"extras/trigger-hook.py selftest fallito: {e}")

    rs_src = (ROOT / "tests" / "run_suite.py").read_text(encoding="utf-8")
    tree = ast.parse(rs_src)
    cases_node = next(
        n.value
        for n in tree.body
        if isinstance(n, ast.Assign) and any(getattr(t, "id", "") == "CASES" for t in n.targets)
    )
    total = 0
    matched = 0
    for elt in cases_node.elts:
        cid = ast.literal_eval(elt.elts[0])
        p0 = ast.literal_eval(elt.elts[1].elts[0])
        exp = not cid.startswith("N1") and not cid.startswith("N2")
        got = bool(mod.wanted(p0))
        total += 1
        if got == exp:
            matched += 1
        else:
            errors.append(f"Hook mismatch su {cid}: atteso {exp}, ottenuto {got}")

    for en_prompt in (
        "help me adapt this prompt for Cursor",
        "split and simplify this prompt",
        "decompile this prompt",
        "break down this long prompt",
        "rewrite this rough idea into a prompt for Claude Code",
        "rielabora questa idea in un prompt per Cursor",
    ):
        if not mod.wanted(en_prompt):
            errors.append(f"Hook EN mancato: {en_prompt!r}")

    return f"OK (selftest + {matched}/{total} casi suite + trigger EN)"


def main() -> int:
    errors: list[str] = []
    results = [
        ("SKILL.md", check_skill_md(errors)),
        ("Indici e ancore", check_tocs_and_anchors(errors)),
        ("Riferimenti interni", check_internal_refs(errors)),
        ("Scansione segreti", check_secrets(errors)),
        ("Hook e matrice suite", check_hook_and_suite(errors)),
    ]
    for label, status in results:
        print(f"- {label:22s}: {status}")
    if errors:
        print("\nERRORI:")
        for err in errors:
            print(f"  FAIL: {err}")
        return 1
    print("\nALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
