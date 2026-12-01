"""Indexe la bibliothèque d'assets de MK Apps.

Usage :  python indexer_assets.py kenney

Parcourt kenney/<pack>/... et écrit kenney/catalogue.json :
une ligne par asset (image, son, police) (chemin, pack, nom, taille en pixels, tags tirés du nom).
Claude lit ce catalogue (texte léger) pour choisir un sprite sans ouvrir les images.
"""
import json, re, struct, sys
from pathlib import Path

IMAGES = {".png", ".svg", ".jpg", ".jpeg", ".gif", ".webp"}
SONS = {".ogg", ".wav", ".mp3"}
POLICES = {".ttf", ".otf", ".woff", ".woff2"}
EXTS = IMAGES | SONS | POLICES
SKIP = {"sample", "screenshot", "thumbnail", "license", "spritesheet_preview"}


def taille_png(p: Path):
    with p.open("rb") as f:
        tete = f.read(24)
    if tete[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", tete[16:24])
    return None


def taille_svg(p: Path):
    txt = p.read_text(errors="ignore")[:2000]
    m = re.search(r'viewBox="[\d.\-]+[ ,]+[\d.\-]+[ ,]+([\d.]+)[ ,]+([\d.]+)"', txt)
    return (round(float(m[1])), round(float(m[2]))) if m else None


def tags(nom: str):
    mots = re.split(r"[_\-\s.]+|(?<=[a-z])(?=[A-Z])|(?<=\D)(?=\d)", nom)
    return sorted({m.lower() for m in mots if m and not m.isdigit() and len(m) > 1})


def main(racine: Path):
    items = []
    for p in sorted(racine.rglob("*")):
        if p.suffix.lower() not in EXTS or not p.is_file():
            continue
        rel = p.relative_to(racine)
        if any(s in str(rel).lower() for s in SKIP):
            continue
        dim = taille_png(p) if p.suffix.lower() == ".png" else (
            taille_svg(p) if p.suffix.lower() == ".svg" else None)
        items.append({
            "chemin": rel.as_posix(),
            "pack": rel.parts[0] if len(rel.parts) > 1 else "",
            "nom": p.stem,
            "type": "image" if p.suffix.lower() in IMAGES else ("son" if p.suffix.lower() in SONS else "police"),
            "taille": f"{dim[0]}x{dim[1]}" if dim else None,
            "tags": tags(p.stem) + [t.lower() for t in rel.parts[1:-1]],
        })
    packs = {}
    for it in items:
        packs[it["pack"]] = packs.get(it["pack"], 0) + 1
    out = {"total": len(items), "packs": packs, "assets": items}
    (racine / "catalogue.json").write_text(
        json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(items)} assets indexés dans {len(packs)} packs -> {racine / 'catalogue.json'}")
    for k, v in sorted(packs.items()):
        print(f"  {k}: {v}")


if __name__ == "__main__":
    main(Path(sys.argv[1] if len(sys.argv) > 1 else "assets"))
