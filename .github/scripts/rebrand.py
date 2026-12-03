from pathlib import Path

ROOT = Path(".")
EXTENSIONS = {".html", ".md"}
REPLACEMENTS = [
    ("ToolForgeHub", "Frezilo"),
    ("ToolForge Hub", "Frezilo"),
    ("FreeToolHub", "Frezilo"),
    ("Free Tool Hub", "Frezilo"),
    ("Tool<span>ForgeHub</span>", "Frezilo"),
    ("toolforgehub's", "Frezilo's"),
]

changed = []
for path in ROOT.rglob("*"):
    if not path.is_file() or path.suffix.lower() not in EXTENSIONS:
        continue
    if ".git" in path.parts or "node_modules" in path.parts:
        continue
    try:
        original = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    updated = original
    for old, new in REPLACEMENTS:
        updated = updated.replace(old, new)
    if updated != original:
        path.write_text(updated, encoding="utf-8")
        changed.append(str(path))

print("Updated brand references in", len(changed), "files:")
for name in changed:
    print("-", name)
