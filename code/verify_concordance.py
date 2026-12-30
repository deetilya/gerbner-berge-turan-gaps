"""Check the manuscript table against the exact Lean source. No Lean execution."""

import hashlib
import re
from pathlib import Path

if not __debug__:
    raise SystemExit("Assertions required. Run Python without -O or -OO.")

ROOT = Path(__file__).resolve().parents[1]
DIGEST = "be455e1349ff5aca442cb9080a4cc0843aa1c87e52d0b27de70ae6977f1eeaa6"


def declarations(lines):
    """Track the top-level sections and namespaces used in this pinned source."""
    scopes = []
    names = {}
    declaration = re.compile(
        r"^(?:(?:private|protected|noncomputable) )*"
        r"(?:def|abbrev|theorem|lemma|inductive|structure) ([\w.']+)"
    )
    for index, line in enumerate(lines, 1):
        if match := re.fullmatch(r"namespace (\w+)", line):
            scopes.append((match[1], True))
        elif match := re.fullmatch(r"(?:noncomputable )?section(?: (\w+))?", line):
            scopes.append((match[1], False))
        elif match := re.fullmatch(r"end(?: (\w+))?", line):
            assert scopes and scopes.pop()[0] == match[1], (index, line)
        elif match := declaration.match(line):
            prefix = [key for key, is_namespace in scopes if is_namespace]
            name = ".".join([*prefix, match[1]])
            assert name not in names, name
            names[name] = index
    assert not scopes
    return names


def main():
    raw = (ROOT / "lean/GerbnerBergeTuran.lean").read_bytes()
    source = raw.decode("utf-8")
    assert hashlib.sha256(raw).hexdigest() == DIGEST
    assert len(raw) == 304672 and raw.count(b"\n") == 6027 and b"\r" not in raw
    assert not re.search(r"\b(sorry|admit|axiom|native_decide)\b", source)
    names = declarations(source.splitlines())
    tex = (ROOT / "paper/manuscript.tex").read_bytes().decode("ascii")
    assert DIGEST[:32] + "\\\\\n" + DIGEST[32:] in tex
    after = tex.split(r"\label{tab:lean}", 1)[1]
    table = after.split(r"\midrule", 1)[1].split(r"\bottomrule", 1)[0].strip()
    checked = set()
    for row in table.splitlines():
        match = re.fullmatch(r"[^&]+ & \\cl\{([^{}]+)\} & (\d+)\\\\", row)
        assert match, row
        name, number = match.groups()
        name = name.replace(r"\_", "_")
        assert name not in checked and names.get(name) == int(number), (
            name,
            number,
            names.get(name),
        )
        checked.add(name)
        print(f"{number:>4}  {name}")
    assert len(checked) == 40 and "OMA.disproof" in checked
    print(f"PASS: {len(checked)} distinct qualified names and declaration start lines.")
    print(
        f"Lean proof: {len(raw)} bytes, {len(source.splitlines())} lines, SHA-256 {DIGEST}"
    )


if __name__ == "__main__":
    main()
