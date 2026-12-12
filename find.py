"""Search by field, mathematical consequence or text. With no flags, search the field guide."""
import argparse
import csv
import json
from pathlib import Path
import unicodedata

root = Path(__file__).resolve().parent

def fold(text):
    return ''.join(ch for ch in unicodedata.normalize("NFKD", text.casefold())
                   if not unicodedata.combining(ch))

def table(name):
    with (root / 'fields' / (name + '.tsv')).open(encoding='utf-8', newline='') as f:
        yield from csv.DictReader(f, delimiter='\t')

def main():
    key = json.loads((root / 'fields/index.json').read_text(encoding='utf-8'))
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('terms', nargs='*')
    parser.add_argument('--field', '--topic', choices=key['fields'])
    parser.add_argument('--type', choices=key['types'])
    parser.add_argument('--priority', choices=['first'] + key['priorities'])
    parser.add_argument('--list', action='store_true', help='show the available fields, types and priorities')
    parser.add_argument('--collection', help='collection name, as in the data filename')
    parser.add_argument('--status', help='original status, such as documented, historical or rejected')
    parser.add_argument('--full', action='store_true', help='include the argument and sources')
    parser.add_argument('--json', action='store_true', help='output one JSON object per matching record')
    scope = parser.add_mutually_exclusive_group()
    scope.add_argument('--catalogue', action='store_true', help='include all primary entries')
    scope.add_argument('--register', action='store_true', help='search only supplementary registers')
    scope.add_argument('--all', action='store_true', help='search the full archive and registers')
    args = parser.parse_args()
    if args.list:
        for section in ('fields', 'types', 'guide'):
            print(section.capitalize())
            for k, v in key[section].items():
                print('  ' + k + '  ' + v)
        print('  first  Alias for statement')
        print('Other archive classes\n  ' + ', '.join(p for p in key['priorities'] if p not in key['guide']))
        return
    cases = {c['lead']: c for c in table('cases')}
    byid = list(table('records'))
    terms = [fold(x) for x in args.terms]
    exact = len(terms) == 1 and any(fold(row['id']) == terms[0] for row in byid)
    primary = args.all or args.catalogue or args.status or exact or args.priority
    priority = 'statement' if args.priority == 'first' else args.priority
    included = {}
    for r in byid:
        reg, p, rid, topic = r['register'], r['priority'], r['id'], r['field']
        if exact and fold(rid) != terms[0]:
            continue
        if reg != '-' and not (args.register or args.all or (exact and not args.catalogue)):
            continue
        if reg == '-' and (args.register or (not primary and r['lead'] == '-')):
            continue
        if (args.field and args.field != topic) or (args.type and args.type != r['type']):
            continue
        if priority and priority != p:
            continue
        included[reg, int(r['line']), rid] = r
    results = []
    order = {p: j for j, p in enumerate(key['priorities'])}
    rank = {i: j for j, i in enumerate(cases)}
    regs = {r for r, line, i in included}
    for folder in ('data', 'registers'):
        for path in sorted((root / folder).glob('*.jsonl')):
            reg = path.stem if folder == 'registers' else '-'
            if reg not in regs or (args.collection and args.collection != path.stem):
                continue
            with path.open(encoding='utf-8') as f:
                for ln, line in enumerate(f, 1):
                    z = json.loads(line)
                    r = included.get((reg, ln if reg != '-' else 0, z['id']))
                    if r is None or (args.status and args.status != z['status']):
                        continue
                    topic, p, lead = r['field'], r['priority'], r['lead']
                    x = cases.get(lead, {})
                    if terms and not exact:
                        text = fold(' '.join(str(v) for v in z.values()) + ' ' +
                                    ' '.join(x.values()) + ' ' + key['fields'][topic] + ' ' + p)
                        if not all(word in text for word in terms):
                            continue
                    z.update(field=topic, priority=p)
                    if reg != '-':
                        z.update(register=reg, register_line=ln)
                    if x:
                        z.update(issue_type=r['type'], question=x['question'], effect=x['mathematical_effect'],
                                 field_note='fields/' + topic + '.md#' + lead.lower())
                    sort = (key['fields'][topic], order[p], rank.get(lead, len(rank)), fold(z['work']),
                            z['locator'], z['id'])
                    results.append((sort, lead, z))
    seen = set()
    for _, lead, z in sorted(results, key=lambda a: a[0]):
        if args.json:
            print(json.dumps(z, ensure_ascii=False))
        elif args.full:
            print('\n'.join(f'{k}  {v}' for k, v in z.items() if v), end='\n\n')
        elif lead != '-':
            if lead in seen:
                continue
            seen.add(lead)
            print(' · '.join([key['fields'][z['field']], z['question'], z['priority'],
                              cases[lead]['passage'], z['id'] if exact else cases[lead]['records']]))
        else:
            print(' · '.join(str(z.get(k, '')) for k in ('field', 'priority', 'id', 'status', 'work', 'locator')))
    if not args.json:
        print(f'{len(results)} matching records' + (f' · {len(seen)} field questions' if seen else ''))

if __name__ == '__main__':
    main()
