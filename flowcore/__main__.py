import argparse
import json
from pathlib import Path
from .engine import run


def main():
    p = argparse.ArgumentParser(description='Execute a JSON automation graph.')
    p.add_argument('workflow', type=Path)
    p.add_argument('--output', type=Path)
    a = p.parse_args()
    try:
        result = run(json.loads(a.workflow.read_text(encoding='utf-8')))
        output = json.dumps(result, ensure_ascii=True, indent=2)
        if a.output:
            with a.output.open('x', encoding='utf-8') as f:
                f.write(output + '\n')
        else:
            print(output)
    except (OSError, ValueError, KeyError, TypeError) as e:
        p.exit(1, str(e) + '\n')


if __name__ == '__main__':
    main()
