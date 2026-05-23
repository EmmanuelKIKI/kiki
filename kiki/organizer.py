import os
import shutil
from pathlib import Path

# ── Catégories et extensions associées ──────────────────────────────────────
CATEGORIES = {
    "Images":      [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".bmp", ".tiff", ".ico"],
    "Documents":   [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".xls", ".pptx", ".ppt", ".csv", ".odt", ".ods"],
    "Vidéos":      [".mp4", ".avi", ".mov", ".mkv", ".wmv", ".flv", ".webm", ".m4v"],
    "Musique":     [".mp3", ".wav", ".flac", ".aac", ".ogg", ".wma", ".m4a"],
    "Archives":    [".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".xz"],
    "Programmes":  [".exe", ".msi", ".dmg", ".pkg", ".deb", ".rpm", ".appimage"],
    "Code":        [".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c", ".json", ".xml", ".sh"],
}


def detecter_categorie(extension: str) -> str:
    ext = extension.lower()
    for categorie, extensions in CATEGORIES.items():
        if ext in extensions:
            return categorie
    return "Autres"


def previsualiser(dossier: str) -> list:
    dossier_path = Path(dossier)
    mouvements = []
    for fichier in dossier_path.iterdir():
        if fichier.is_dir():
            continue
        categorie = detecter_categorie(fichier.suffix)
        destination = dossier_path / categorie / fichier.name
        mouvements.append({
            "fichier": fichier.name,
            "categorie": categorie,
            "destination": str(destination),
            "source": str(fichier),
        })
    return mouvements


def organiser(dossier: str, mouvements: list) -> list:
    dossier_path = Path(dossier)
    log = []
    for m in mouvements:
        source = Path(m["source"])
        dossier_cible = dossier_path / m["categorie"]
        dossier_cible.mkdir(exist_ok=True)
        destination = dossier_cible / source.name
        compteur = 1
        while destination.exists():
            destination = dossier_cible / f"{source.stem}_{compteur}{source.suffix}"
            compteur += 1
        shutil.move(str(source), str(destination))
        log.append(f"✅ {source.name}  →  {m['categorie']}/")
    return log
