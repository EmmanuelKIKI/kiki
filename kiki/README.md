# 🗂️ Kiki — File Organizer

Application Windows pour organiser automatiquement tes fichiers par catégorie.

---

## 🚀 Créer le .exe (une seule fois)

### Étape 1 — Installer Python
1. Va sur https://www.python.org/downloads/
2. Télécharge **Python 3.12** (bouton jaune "Download Python")
3. Lance l'installateur
4. ⚠️ **IMPORTANT** : coche la case **"Add Python to PATH"** avant de cliquer Installer

### Étape 2 — Installer PyInstaller
Ouvre l'**Invite de commandes** (cherche "cmd" dans le menu Démarrer) et tape :
```
pip install pyinstaller
```

### Étape 3 — Créer le .exe
Dans l'Invite de commandes, navigue jusqu'au dossier kiki :
```
cd chemin\vers\kiki
```
Puis lance :
```
pyinstaller --onefile --windowed --name "Kiki" kiki.py
```

### Étape 4 — Récupérer le .exe
Le fichier **Kiki.exe** sera dans le dossier `dist/`.
Tu peux le copier n'importe où et le partager — aucune installation requise pour l'utiliser.

---

## 📖 Utilisation

1. Double-clique sur **Kiki.exe**
2. Clique sur **"Choisir un dossier"**
3. Clique sur **"Prévisualiser"** pour voir ce qui va être organisé
4. Clique sur **"Exécuter l'organisation"**

---

## 🗂️ Catégories créées

| Dossier    | Extensions                              |
|------------|-----------------------------------------|
| Images     | .jpg .png .gif .webp .svg ...           |
| Documents  | .pdf .docx .txt .xlsx .pptx ...         |
| Vidéos     | .mp4 .avi .mov .mkv ...                 |
| Musique    | .mp3 .wav .flac .aac ...               |
| Archives   | .zip .rar .7z .tar ...                  |
| Programmes | .exe .msi .dmg ...                      |
| Code       | .py .js .html .css ...                  |
| Autres     | tout le reste                           |

---

## 🔒 Sécurité
- Les fichiers sont **déplacés**, jamais supprimés
- Une confirmation est demandée avant chaque action
- Les conflits de noms sont gérés automatiquement
