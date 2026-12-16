from pathlib import Path
from PIL import Image

MAX_BYTES = 1048576
TARGET_SIZE = (1024, 1024)
QUANTIZE_STEPS = (256, 192, 160, 128, 96, 64)


def main() -> None:
    base_dir = Path(__file__).resolve().parent
    src_path = base_dir / "asset-source.png"
    out_path = base_dir / "entry-asset.png"

    with Image.open(src_path) as raw:
        img = raw.convert("RGB").resize(TARGET_SIZE, Image.Resampling.LANCZOS)

    img.save(out_path, format="PNG", optimize=True, compress_level=9)

    if out_path.stat().st_size > MAX_BYTES:
        for colors in QUANTIZE_STEPS:
            quantized = img.quantize(colors=colors, method=Image.Quantize.FASTOCTREE)
            quantized.save(out_path, format="PNG", optimize=True, compress_level=9)
            if out_path.stat().st_size <= MAX_BYTES:
                break

    with Image.open(out_path) as verified:
        dimensions = verified.size

    byte_size = out_path.stat().st_size
    assert dimensions == TARGET_SIZE, f"Expected {TARGET_SIZE}, got {dimensions}"
    assert byte_size <= MAX_BYTES, f"File too large: {byte_size} > {MAX_BYTES} bytes"

    print(f"Dimensions: {dimensions[0]}x{dimensions[1]}")
    print(f"Byte size: {byte_size}")


if __name__ == "__main__":
    main()
