from rich.console import Console

from modules.checker import check
from modules.config import load_config
from modules.logger import logger

console = Console()


def main():
    console.rule("[bold cyan]AICOS v1.0")

    check()

    config = load_config()

    logger.info("Config Loaded")

    console.print("[green][OK] Folder Check Passed")
    console.print("[green][OK] Logger Ready")
    console.print(config)
    console.print("[bold green]Project Ready")


if __name__ == "__main__":
    main()
