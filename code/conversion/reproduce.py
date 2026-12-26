"""Run fnirs_bids.convert with the bundled census inputs and sourcedata/ as the release root (metadata enrichment step)."""
import argparse, json, os, sys
ap = argparse.ArgumentParser()
for k in ('--id', '--source', '--inputs', '--out', '--work', '--config', '--commit'):
    ap.add_argument(k, required=k not in ('--config',))
a = ap.parse_args()
sys.path.insert(0, os.getcwd())
from fnirs_bids import convert as C
plan = json.load(open(os.path.join(a.inputs, 'plan_row.json')))
row = json.load(open(os.path.join(a.inputs, 'census_row.json')))
old = plan['local_path'].rstrip('/')
src = os.path.abspath(a.source)
def reroot(x):
    if isinstance(x, str):
        return x.replace(old, src)
    if isinstance(x, list):
        return [reroot(v) for v in x]
    if isinstance(x, dict):
        return {k: reroot(v) for k, v in x.items()}
    return x
plan = reroot(plan); row = reroot(row)
# Read the pinned source directly. Equal file sizes do not imply duplicate runs.
from zipfile import ZipFile
with ZipFile(os.path.join(src, 'FineMI.zip')) as archive:
    members = archive.namelist()
runs = sorted(name for name in members if name.endswith('/NIRS.wl1'))
if len(runs) != 141 or len(set(runs)) != 141:
    raise ValueError('Expected 141 distinct NIRx runs in Figshare release 3')
for run in runs:
    if any(run[:-3] + suffix not in members for suffix in ('wl2', 'hdr', 'evt')):
        raise ValueError('Incomplete NIRx recording in FineMI.zip')
meas = {'recordings': [{'format': 'nirx', 'path': 'FineMI.zip!' + name} for name in runs]}
C.load_plan = lambda pid: plan
C.load_row = lambda cid: row
C.load_measure = lambda cid: meas
argv = ['--id', a.id, '--out', a.out, '--work', a.work, '--commit', a.commit, '--limit', '0']
if a.config and os.path.exists(a.config):
    argv += ['--config', a.config]
sys.exit(C.main(argv))
