"""Render one private reading exercise, omitting the version name and key."""
import argparse
from pathlib import Path

CHOICE = {'pair': 'Pra miva', 'number': 'Zoi miva', 'bare': 'Miva'}


def render(version):
    source = Path(__file__).with_name('notice.txt').read_text(encoding='utf-8')
    return source.format(opening=CHOICE[version])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('version', choices=CHOICE)
    print(render(parser.parse_args().version), end='')
