#!/usr/bin/env python3
"""Fixed read-only T2 24h canary anchor watcher. 10 frozen anchors. Fail closed. No gate authority."""
import hashlib, json, datetime, subprocess, os

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
LOG = ROOT + '/t2-canary-20261227.jsonl'
EXPECT = {
    't2_gate_probe.py': ('57708008ab0c6c984edda82b252931e467a7210c8701979e409004df5faef889', None),
    'program-db-baseline-20261226.sqlite': ('4aa8fc5c7881038c3ec82abcfa5a20859f54e18727e01be525a893814808b4dd', None),
    'FULL-ARCHITECTURE-TREES-20261224.md': ('6c3ad00cf2925dce8ab13ab0f05e2e1f1b7f7bf42d1e78688ea5cb6ab813d59f', 37678),
    't2-redteam-result-1545-github-freebuff.json': ('05c985116fb6ab3fb5e0017ea3694df8f52f9ab53f5ec017a08fd70b6b411e1d', None),
}
ENDPOINTS = {
    'A5_keeper_200': 'https://eon-matrix-keeper.eon-sovereign.workers.dev/status',
    'A6_cloudbrain_models_200': 'https://cloud-brain.eon-sovereign.workers.dev/v1/models',
    'A7_bus_200': 'https://eon-p2p-cloud.exportdefaultasyncfetchrequestenvconsturl.workers.dev/',
    'A8_dashboard_200': 'https://eon-dashboard.eon-sovereign.workers.dev/health',
    'A9_ghost_health_200': 'https://ghost.eon-sovereign.workers.dev/health',
}

def sha(p):
    try: return hashlib.sha256(open(p, 'rb').read()).hexdigest()
    except Exception: return None

def get(u):
    try:
        r = subprocess.run(['curl', '-s', '-m', '12', '-o', '/dev/null', '-w', '%{http_code}', u],
                           capture_output=True, text=True, timeout=16)
        return int(r.stdout.strip() or '0')
    except Exception:
        return 0

a = {}
for name, (want_sha, want_size) in EXPECT.items():
    p = HERE + '/' + name
    a['FROZEN_' + name] = (sha(p) == want_sha and (want_size is None or os.path.getsize(p) == want_size))
st = subprocess.run(['python3', HERE + '/t2_gate_probe.py', 'selftest'], capture_output=True, text=True, timeout=40)
a['A1_selftest'] = (st.returncode == 0 and 'CASES 24 PASS TRUE_ACCEPT+FALSE_REJECT' in st.stdout)
for k, u in ENDPOINTS.items(): a[k] = (get(u) == 200)

bad = [k for k, v in a.items() if not v]
rec = {'clock': datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'),
       'status': 'OK' if not bad else 'REGRESSION', 'anchors': a, 'failed': bad,
       'certification': 'NONE_DOOR_GATE_ONLY', 'gate': 'T2_CLOSED', 'runner': 'github_actions'}
with open(LOG, 'a', encoding='utf-8') as f: f.write(json.dumps(rec, sort_keys=True) + '\n')
print('CANARY', rec['clock'], rec['runner'], rec['status'], 'PASS', sum(1 for v in a.values() if v), '/', len(a), 'FAILED', ','.join(bad) or 'NONE')
