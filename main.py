from pathlib import Path
import shutil
import sys

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1048576


def copy_asset(src: Path, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, dest)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    asset_path = base_dir / "entry-asset.png"

    if not asset_path.is_file():
        sys.exit(f"Error: asset not found at {asset_path}")

    file_size = asset_path.stat().st_size
    if file_size > MAX_BYTES:
        sys.exit(
            f"Error: {asset_path.name} is {file_size} bytes, exceeding the {MAX_BYTES}-byte limit."
        )

    with asset_path.open("rb") as f:
        signature = f.read(8)

    if signature != PNG_SIGNATURE:
        sys.exit(f"Error: {asset_path.name} does not have a valid 8-byte PNG signature.")

    primary_dest = Path("/output/entry.png")
    fallback_dest = base_dir / "output" / "entry.png"

    try:
        copy_asset(asset_path, primary_dest)
        dest = primary_dest
    except OSError:
        copy_asset(asset_path, fallback_dest)
        dest = fallback_dest

    print(dest)


if __name__ == "__main__":
    main()
