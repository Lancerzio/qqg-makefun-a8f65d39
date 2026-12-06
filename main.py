"""Place the original Little Lantern illustration in the contest output."""
from pathlib import Path
import os


def draw():
    output = Path(os.environ.get('MAKEFUN_OUTPUT_DIR', '/output'))
    target = output / 'entry.png'
    target.write_bytes(Path(__file__).with_name('little-lantern.png').read_bytes())


if __name__ == '__main__':
    draw()
