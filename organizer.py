from pathlib import Path
import shutil
import sys


def organize_folder(folder_path: str) -> None:
    folder = Path(folder_path)
    if not folder.exists() or not folder.is_dir():
        print('Folder not found.')
        return

    for item in folder.iterdir():
        if item.is_file():
            extension = item.suffix[1:] if item.suffix else 'no_extension'
            target_dir = folder / extension
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target_dir / item.name))

    print('Files organized successfully.')


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print('Usage: python organizer.py /path/to/folder')
    else:
        organize_folder(sys.argv[1])
