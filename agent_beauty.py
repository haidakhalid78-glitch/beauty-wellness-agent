from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "site-template.html"
DESTINATION = ROOT / "index.html"

def generate_beauty_website():
    if not SOURCE.is_file():
        raise FileNotFoundError("site-template.html is missing")
    shutil.copyfile(SOURCE, DESTINATION)
    print(f"Site template copied to {DESTINATION.name}")
    return DESTINATION

if __name__ == "__main__":
    generate_beauty_website()
