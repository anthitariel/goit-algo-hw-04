import argparse
from pathlib import Path
import shutil
import sys

def parse_arguments():
    # Parse CLI arguments for source and destination directories
    parser = argparse.ArgumentParser(description="Recursively copy and sort files by extension.")
    parser.add_argument("source", type=str, help="Path to the source directory")
    parser.add_argument("dist", type=str, nargs="?", default="dist", help="Path to the destination directory (default: dist)")
    return parser.parse_args()

def copy_and_sort_files(src_dir: Path, dist_dir: Path):
    try:
        # Iterate over all items in the current directory
        for item in src_dir.iterdir():
            if item.is_dir():
                # Recursively process subdirectory
                copy_and_sort_files(item, dist_dir)
            elif item.is_file():
                # Get file extension or use 'no_ext' if empty
                ext = item.suffix.lstrip('.').lower() or "no_ext"
                target_folder = dist_dir / ext
                
                # Create destination folder if it doesn't exist
                target_folder.mkdir(parents=True, exist_ok=True)
                
                # Copy file safely
                shutil.copy2(item, target_folder / item.name)
    except PermissionError as e:
        print(f"Permission denied: {e}", file=sys.stderr)
    except Exception as e:
        print(f"Error processing {src_dir}: {e}", file=sys.stderr)

def main():
    args = parse_arguments()
    src_path = Path(args.source)
    dist_path = Path(args.dist)

    if not src_path.exists() or not src_path.is_dir():
        print(f"Error: Source directory '{src_path}' does not exist or is not a directory.", file=sys.stderr)
        sys.exit(1)

    print(f"Sorting files from '{src_path}' to '{dist_path}'...")
    copy_and_sort_files(src_path, dist_path)
    print("Sorting completed successfully.")

if __name__ == "__main__":
    main()