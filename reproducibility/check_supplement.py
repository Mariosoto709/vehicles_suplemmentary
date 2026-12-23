"""Validate supplementary structure, links, archived tables and source hashes.

Uses Python's standard library. No optimization, OSRM or physical certification.
"""
import argparse, csv, hashlib, json, re, statistics
from pathlib import Path
from urllib.parse import unquote, urlsplit


def rows(path):
    with path.open(encoding='utf-8-sig', newline='') as f: return list(csv.DictReader(f))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    args = parser.parse_args(); root = args.root.resolve(); inv = json.loads((root/'INVENTORY.json').read_text())
    sections = sorted((root/'docs').glob('S[0-9][0-9]-*.md'))
    assert [int(p.name[1:3]) for p in sections] == list(range(1,12))
    table_numbers = []; figures = []; links = 0
    for p in sections:
        text = p.read_text(encoding='utf-8')
        table_numbers += list(map(int, re.findall(r'(?m)^(?:#{1,6}\s+)?(?:\*\*)?Table S(\d+)\.', text)))
        figures += list(map(int, re.findall(r'<figcaption>Figure S(\d+)\.', text)))
    assert sorted(table_numbers) == list(range(1,27)), table_numbers
    assert sorted(figures) == [1,2], figures
    for p in [root/'README.md', root/'data/README.md', *sections, *sorted((root/'reproducibility').rglob('*.md')), root/'explorer/README.md']:
        text = p.read_text(encoding='utf-8')
        assert not re.search(r'DATA NEEDED|EVIDENCE NEEDED|co-author review|provisional', text, re.I), p
        for dest in re.findall(r'\[[^\]]*\]\(([^)]+)\)',text) + re.findall(r'<img[^>]+src="([^"]+)"', text):
            u=urlsplit(dest)
            if u.scheme or dest.startswith('#'): continue
            target=(p.parent/unquote(u.path)).resolve()
            assert target.is_relative_to(root) and target.exists(), (p,dest)
            links += 1
    for name,digest in inv['protected_scientific_sha256'].items():
        data=(root/name).read_bytes()
        if Path(name).suffix in ('.csv','.json','.py'):
            data=data.replace(b'\r\n',b'\n')
        assert hashlib.sha256(data).hexdigest()==digest, name
    catalogs=rows(root/'data/CATALOGUE_PATH_COUNTS.csv')
    assert len(catalogs)==27 and len({r['domain'] for r in catalogs})==27
    assert sum(int(r['pairs']) for r in catalogs)==27124
    assert max(int(r['maximum']) for r in catalogs)==8
    assert sum(int(r['pairs_above_four']) for r in catalogs)==179
    assert sum(int(r['pairs_above_four'])>0 for r in catalogs)==10
    for r in catalogs:
        assert re.fullmatch(r'[0-9a-f]{64}',r['sha256'])
    status=json.loads((root/'data/FINAL_STATUS.json').read_text())
    assert (status['domains'],status['ABC_comparisons'],status['exact_references'],status['preliminary_references'])==(27,135,9,18)
    eps=rows(root/'data/EPSILON_ORIGINAL.csv')
    assert len(eps)==405 and sum(r['attained'].lower()=='true' for r in eps)==376
    allowance=rows(root/'data/ALLOWANCE_RESULTS.csv')
    selected={(r['case'],r['seed'],r['strategy']):r for r in allowance if float(r['premium_budget'])==.05}
    assert len(allowance)==1080 and len(selected)==270
    B={k[:2]:v for k,v in selected.items() if k[2]=='B'}; C={k[:2]:v for k,v in selected.items() if k[2]=='C'}
    assert round(statistics.median(100*float(r['relative_H_reduction']) for r in B.values()),2)==5.95
    assert round(statistics.median(100*float(r['relative_H_reduction']) for r in C.values()),2)==9.75
    assert round(statistics.median(100*(float(C[k]['relative_H_reduction'])-float(B[k]['relative_H_reduction'])) for k in B),2)==4.27
    domains=rows(root/'data/DOMAIN_AGGREGATES_27.csv')
    assert len(domains)==27 and round(statistics.median(float(r['C_minus_B_pp']) for r in domains),2)==4.14
    cycling=rows(root/'data/CYCLING_BC_5PCT.csv'); assert len(cycling)==45
    for r in cycling:
        for strategy in ('B','C'):
            original=selected[r['case'],r['seed'],strategy]
            assert r['physical_'+strategy]==original['physical'] and r['id_'+strategy]==original['id']
            assert float(r['H_total_'+strategy])==float(original['H'])
        assert abs(float(r['delta_total'])-sum(float(r['delta_'+k]) for k in ('corridor','signal','other')))<1e-10
    assert sum(r['primary_component']=='intersection' for r in cycling)==40
    assert sum(r['primary_component']=='unchanged' for r in cycling)==5
    assert (root/'supplementary.pdf').is_file()
    print(json.dumps(dict(status='PASSED',sections=11,tables=26,figures=2,
          electronic_tables=9,relative_links=links,paired_runs=135,cycling_pairs=45,
          epsilon_attained=376,epsilon_unattained=29,
          protected_files=len(inv['protected_scientific_sha256']),
          qualification='Archived-table and byte-integrity checks; not new physical certification'),indent=2))


if __name__=='__main__': main()
