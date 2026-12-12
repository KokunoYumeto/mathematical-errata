"""Find a work, hypothesis, correction or stable ID with the standard library."""
import argparse
import json
import pathlib
import unicodedata

def fold(text):
    return ''.join(ch for ch in unicodedata.normalize("NFKD", text.casefold())
                   if not unicodedata.combining(ch))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('terms', nargs='*')
    parser.add_argument('--collection', help='collection name, as in the data filename')
    parser.add_argument('--status', help='e.g. documented, historical, rejected')
    parser.add_argument('--full', action='store_true', help='show all fields')
    parser.add_argument('--json', action='store_true', help='print JSON Lines')
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument('--register', action='store_true', help='search the supplementary registers')
    scope.add_argument('--all', action='store_true', help='search the catalogue and supplementary registers together')
    args = parser.parse_args()
    terms = [fold(x) for x in args.terms]
    root = pathlib.Path(__file__).resolve().parent
    folders = ('data', 'registers') if args.all else ('registers',) if args.register else ('data',)
    count = 0
    for p in (path for folder in folders for path in sorted((root / folder).glob('*.jsonl'))):
        if args.collection and p.stem != args.collection:
            continue
        with p.open(encoding='utf-8') as f:
            for line in f:
                rec = json.loads(line)
                if args.status and rec['status'] != args.status:
                    continue
                text = fold(' '.join(str(s) for s in rec.values()))
                if not all(word in text for word in terms):
                    continue
                count += 1
                if args.all and not args.json:
                    print('[' + p.parent.name + '] ', end='')
                if args.json:
                    print(line.rstrip())
                elif args.full:
                    print('\n'.join(f'{k}  {v}' for k,v in rec.items() if v), end='\n\n')
                else:
                    print(' · '.join(rec.get(k,'') for k in ('id','status','work','locator')))
    if not args.json:
        print(f'{count} matching records')

if __name__ == '__main__':
    main()
