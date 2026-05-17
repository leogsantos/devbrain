"""
Converte claudeskills_linkedin.svg para PNG.
Uso: python scripts/svg_to_png.py
"""

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).parent.parent
SVG_PATH  = REPO_ROOT / "claudeskills_linkedin.svg"
PNG_PATH  = REPO_ROOT / "claudeskills_linkedin.png"


def convert():
    try:
        import cairosvg
    except ImportError:
        print("Instalando cairosvg...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "cairosvg"])
        import cairosvg

    cairosvg.svg2png(
        url=str(SVG_PATH),
        write_to=str(PNG_PATH),
        output_width=1800,   # 2x para ficar nítido no LinkedIn
        output_height=1000,
    )
    print(f"PNG gerado em: {PNG_PATH}")


if __name__ == "__main__":
    convert()
