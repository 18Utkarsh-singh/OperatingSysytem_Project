import json
from pathlib import Path
from datetime import datetime

def save_json_report(name, data):
    folder=Path("outputs/reports"); folder.mkdir(parents=True,exist_ok=True)
    path=folder/f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    path.write_text(json.dumps(data,indent=2),encoding="utf-8")
    return path

def save_activity(message):
    folder=Path("logs"); folder.mkdir(parents=True,exist_ok=True)
    with (folder/"activity.log").open("a",encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat(timespec='seconds')} | {message}\\n")
