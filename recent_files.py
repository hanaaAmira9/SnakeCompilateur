
import json
from pathlib import Path

RECENT_FILE_PATH = Path("recent_files.json")
MAX_RECENT = 10  # nombre maximum de fichiers récents à stocker

def load_recent_files():
    """Charge la liste des fichiers récents depuis le JSON."""
    if RECENT_FILE_PATH.exists():
        try:
            with open(RECENT_FILE_PATH, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, list):
                    return data
        except Exception:
            pass
    return []

def save_recent_files(recent_list):
    """Enregistre la liste de fichiers récents dans le JSON."""
    try:
        with open(RECENT_FILE_PATH, "w", encoding="utf-8") as f:
            json.dump(recent_list[:MAX_RECENT], f, indent=2)
    except Exception as e:
        print("Erreur sauvegarde fichiers récents:", e)

def add_to_recent(file_path):
    """Ajoute un fichier à la liste des récents, en évitant les doublons."""
    recent = load_recent_files()
    if file_path in recent:
        recent.remove(file_path)
    recent.insert(0, file_path)  # toujours en tête
    save_recent_files(recent)
