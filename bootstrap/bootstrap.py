from pathlib import Path

PROJECT_STRUCTURE = [
    "app",
    "core",
    "modules",
    "knowledge",
    "knowledge/campaign",
    "knowledge/editing",
    "knowledge/styles",
    "knowledge/platforms",
    "knowledge/capcut",
    "knowledge/trends",
    "database",
    "database/campaigns",
    "database/assets",
    "database/styles",
    "database/trends",
    "assets",
    "assets/music",
    "assets/sfx",
    "assets/overlay",
    "assets/background",
    "assets/templates",
    "logs",
    "temp",
    "output",
    "config",
    "docs",
    "tests",
]

FILES = {
    ".env": "OPENAI_API_KEY=\nGROQ_API_KEY=\n",
    "README.md": "# AICOS\n\nAI Content Operating System\n",
    "config/config.yaml": """provider: openai
model: gpt-5.5
resolution: 1920x1080
download_path: temp
output_path: output
log_level: INFO
""",
    "modules/__init__.py": "",
    "modules/logger.py": """from loguru import logger
import sys
from pathlib import Path

Path("logs").mkdir(exist_ok=True)

logger.remove()
logger.add(sys.stdout, level="INFO")
logger.add("logs/project.log", rotation="5 MB")
""",
    "modules/config.py": """import yaml

def load_config():
    with open("config/config.yaml", "r", encoding="utf-8") as f:
        return yaml.safe_load(f)
""",
    "modules/checker.py": """from pathlib import Path

def check():
    folders = ["logs","temp","output","assets","knowledge","database"]
    for folder in folders:
        Path(folder).mkdir(exist_ok=True)
""",
    "main.py": """from rich.console import Console
from modules.logger import logger
from modules.config import load_config
from modules.checker import check

console = Console()

def main():
    console.rule("[bold cyan]AICOS v1.0")
    check()
    config = load_config()
    logger.info("Config Loaded")
    console.print("[green]✔ Folder Check Passed")
    console.print("[green]✔ Logger Ready")
    console.print(config)
    console.print("[bold green]Project Ready")

if __name__ == "__main__":
    main()
"""
}


def create_project():
    print("=" * 50)
    print(" AICOS PROJECT BUILDER")
    print("=" * 50)

    for folder in PROJECT_STRUCTURE:
        Path(folder).mkdir(parents=True, exist_ok=True)
        print(f"[OK] Folder : {folder}")

    for file_path, content in FILES.items():
        path = Path(file_path)

        if not path.exists():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content, encoding="utf-8")
            print(f"[OK] File   : {file_path}")
        else:
            print(f"[SKIP] File : {file_path}")

    print("\n✅ Bootstrap selesai.")


if __name__ == "__main__":
    create_project()