import json
from pathlib import Path
from typing import Dict, List

class RuleEngine:
    @staticmethod
    def load_from_json(path: Path) -> Dict[str, List[str]]:
        with open(path, 'r') as f:
            return json.load(f)
    
    @staticmethod
    def save_default(path: Path) -> None:
        default = {
            "Images": [".jpg", ".jpeg", ".png", ".gif"],
            "Documents": [".pdf", ".docx", ".txt", ".md"],
            "Code": [".py", ".js", ".html", ".css"]
        }
        with open(path, 'w') as f:
            json.dump(default, f, indent=2)