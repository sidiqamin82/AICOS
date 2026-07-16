from pathlib import Path

def check():
    folders = ["logs","temp","output","assets","knowledge","database"]
    for folder in folders:
        Path(folder).mkdir(exist_ok=True)
