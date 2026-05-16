#!/usr/bin/env python3
import argparse
import sys
from pathlib import Path
from organizer.core import FileOrganizer
from organizer.rules import RuleEngine

def main():
    parser = argparse.ArgumentParser(
        description="Smart File Organizer - Sort your files intelligently"
    )
    parser.add_argument("path", help="Directory to organize")
    parser.add_argument("--by-date", action="store_true", help="Organize by date instead of type")
    parser.add_argument("--dry-run", action="store_true", help="Preview changes without moving files")
    parser.add_argument("--rules", type=Path, help="Custom JSON rules file")
    parser.add_argument("--init-rules", type=Path, help="Generate default rules JSON template")
    
    args = parser.parse_args()
    
    if args.init_rules:
        RuleEngine.save_default(args.init_rules)
        print(f"Default rules saved to {args.init_rules}")
        return
    
    source = Path(args.path).expanduser().resolve()
    
    if not source.exists():
        print(f"Error: Directory '{source}' not found", file=sys.stderr)
        sys.exit(1)
    
    rules = None
    if args.rules:
        rules = RuleEngine.load_from_json(args.rules)
    
    organizer = FileOrganizer(source, rules)
    stats = organizer.organize(by_date=args.by_date, dry_run=args.dry_run)
    
    print(f"\nDone! Moved: {stats['moved']}, Skipped: {stats['skipped']}, Errors: {len(stats['errors'])}")
    if stats['errors']:
        for err in stats['errors']:
            print(f"  ⚠️  {err}")

if __name__ == "__main__":
    main()