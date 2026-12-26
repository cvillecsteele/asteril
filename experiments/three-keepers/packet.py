"""Print one keeper's packet. No state, network calls or automatic grading."""
import argparse
from pathlib import Path

HERE = Path(__file__).resolve().parent


def packet(role, note=None):
    if role not in ('ari', 'bo', 'cy'):
        raise ValueError('Unknown role')
    if role == 'ari' and note is not None:
        raise ValueError('The first keeper starts without a note.')
    if role != 'ari' and not (note or '').strip():
        raise ValueError('This keeper needs the preceding note.')
    parts = [(HERE / name).read_text(encoding='utf-8').strip()
             for name in ('lesson.md', role + '.md')]
    if note is not None:
        words = sum(any(letter.isalpha() for letter in w) for w in note.split())
        if not 1 <= words <= 60:
            raise ValueError('Notes must contain 1–60 words.')
        parts.append('Incoming note\n\n' + note.strip())
    return '\n\n---\n\n'.join(parts)


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('role', choices=['ari', 'bo', 'cy'])
    cli.add_argument('note', type=Path, nargs='?')
    args = cli.parse_args()
    try:
        incoming = args.note.read_text(encoding='utf-8') if args.note else None
        print(packet(args.role, incoming))
    except (OSError, ValueError) as exc:
        cli.error(str(exc))
