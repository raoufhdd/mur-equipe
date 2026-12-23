from pathlib import Path

fichiers = sorted(Path("messages").glob("*.txt"))


print(len(fichiers), "messages")
for f in fichiers[1:]:
    for ligne in f.read_text(encoding="utf-8").splitlines():
        print(f.stem, ":", ligne)