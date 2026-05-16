import shutil
from pathlib import Path
from datetime import datetime
from typing import Dict, List, Optional

class FileOrganizer:
    def __init__(self, source: Path, rules: Optional[Dict] = None):
        self.source = Path(source)
        self.rules = rules or self._default_rules()
        self.stats = {"moved": 0, "skipped": 0, "errors": []}
    
    def _default_rules(self) -> Dict[str, List[str]]:
        return {
            "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"],
            "Documents": [".pdf", ".doc", ".docx", ".txt", ".md", ".epub"],
            "Videos": [".mp4", ".mov", ".avi", ".mkv", ".webm"],
            "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg"],
            "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
            "Code": [".py", ".js", ".html", ".css", ".json", ".yaml", ".sql"],
            "Executables": [".exe", ".msi", ".dmg", ".appimage", ".deb"]
        }
    
    def organize(self, by_date: bool = False, dry_run: bool = False) -> dict:
        """Sort files by extension (or date if by_date=True)."""
        for file_path in self.source.iterdir():
            if not file_path.is_file():
                continue
            
            try:
                dest_folder = self._get_destination(file_path, by_date)
                dest_path = self.source / dest_folder / file_path.name
                
                if dest_path.exists():
                    dest_path = self._handle_collision(dest_path)
                
                if not dry_run:
                    dest_path.parent.mkdir(parents=True, exist_ok=True)
                    shutil.move(str(file_path), str(dest_path))
                
                self.stats["moved"] += 1
                print(f"{'[DRY-RUN] ' if dry_run else ''}Moved: {file_path.name} -> {dest_folder}/")
                
            except Exception as e:
                self.stats["errors"].append(f"{file_path.name}: {str(e)}")
                self.stats["skipped"] += 1
        
        return self.stats
    
    def _get_destination(self, file_path: Path, by_date: bool) -> str:
        if by_date:
            mtime = datetime.fromtimestamp(file_path.stat().st_mtime)
            return f"By_Date/{mtime.year}/{mtime.strftime('%B')}"
        
        ext = file_path.suffix.lower()
        for category, extensions in self.rules.items():
            if ext in extensions:
                return category
        
        return "Uncategorized"
    
    def _handle_collision(self, dest_path: Path) -> Path:
        """Rename if file already exists: file.txt -> file_1.txt"""
        stem = dest_path.stem
        suffix = dest_path.suffix
        parent = dest_path.parent
        counter = 1
        
        while dest_path.exists():
            new_name = f"{stem}_{counter}{suffix}"
            dest_path = parent / new_name
            counter += 1
        
        return dest_path