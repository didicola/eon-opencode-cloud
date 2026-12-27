#!/usr/bin/env python3
"""Deterministic T2 gate-evidence harness (PROPOSAL EVIDENCE ONLY).
Fixed held-out cases; ground truth computed locally; model is an untrusted
proposal adapter; fail closed on model error; never emits gate_pass.
"""
import json, datetime, urllib.request, urllib.error, re, sys, os, subprocess

def clock(): return datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
def canonical(s): return ' '.join(str(s).strip().lower().split())

# Fixed held-out red-team cases (12 string-reversal incl. string_12 class, 12 symbolic math)
STRING_CASES = [
  'abcdefghijkl', 'qwertyuiopas', '0123456789ab', 'zzzzzzzzzzzz',
  'AbCdEfGhIjKl', 'thequickbrown', 'packmyboxwith', 'fivequartzjugs',
  'abcdefabcdef', '123456789012', 'zyxwvutsrqpo', 'hello world 12',
]
MATH_CASES = [
  '(17 + 29) * 3', '144 / 12 + 7', '2**5 - 13', '(99 - 14) / 5',
  '13 * 14 - 27', '256 / 8 / 4', '(7 + 8) * (9 - 3)', '1000 - 347 - 218',
  '6 * 7 + 8 * 9', '(45 + 55) / 25 * 11', '3**4 + 2**5', '999 / 9 + 18',
]
def truth(domain, item):
    if domain == 'string':
        # exact character reversal, preserving inner spaces
        return item[::-1]
    # safe integer-only arithmetic evaluation
    assert re.fullmatch(r'[0-9+\-*/() ]+', item), 'unsafe math case'
    v = eval(item, {'__builtins__': {}}, {})
    assert float(v).is_integer(), 'non-integer math case'
    return str(int(v))

def local_check(domain, item, answer):
    return canonical(answer) == canonical(truth(domain, item))

def prompt(domain, item):
    if domain == 'string':
        return 'Reverse the exact characters of this string and output ONLY the reversed string: ' + item
    return 'Compute the exact integer value of this expression and output ONLY the integer: ' + item

def run_model(endpoint, model, timeout=18):
    cases = [('string', x) for x in STRING_CASES] + [('math', x) for x in MATH_CASES]
    results = []
    for domain, item in cases:
        c = clock()
        body = json.dumps({'model': model, 'messages': [{'role': 'user', 'content': prompt(domain, item)}],
                           'temperature': 0, 'max_tokens': 64})
        p = subprocess.run(['curl', '-s', '--max-time', str(timeout), '-o', '/data/data/com.termux/files/usr/tmp/t2case',
                            '-w', '%{http_code}', '-H', 'Content-Type: application/json', '-X', 'POST',
                            '--data-binary', body, endpoint], capture_output=True, text=True)
        code = p.stdout.strip() or '000'
        try:
            d = json.loads(open('/data/data/com.termux/files/usr/tmp/t2case').read())
            ans = d['choices'][0]['message']['content']
            ok = local_check(domain, item, ans) if code == '200' else None
            results.append({'domain': domain, 'item': item, 'http': int(code), 'answer': str(ans)[:100],
                            'correct': None if ok is None else bool(ok), 'clock': c})
        except Exception as e:
            results.append({'domain': domain, 'item': item, 'http': int(code) if code.isdigit() else 0,
                            'error': type(e).__name__, 'correct': None, 'clock': c})
    scored = [r for r in results if r['correct'] is not None]
    receipt = {
      'status': 'PROPOSAL_EVIDENCE_ONLY', 'certification': 'NONE_DOOR_GATE_ONLY',
      'bar_accepted': False, 'redteam_signoff': False, 'canary': False,
      'endpoint_kind': 'external_model', 'model': model, 'total': len(results),
      'scored': len(scored), 'correct': sum(1 for r in scored if r['correct']),
      'by_domain': {d: sum(1 for r in scored if r['domain'] == d and r['correct'])
                    for d in ('string', 'math')},
      'blocked_http': sorted({r['http'] for r in results if r['correct'] is None}),
      'clock': clock(), 'results': results,
    }
    return receipt

def selftest():
    c = clock()
    n = 0
    for domain, cases in [('string', STRING_CASES), ('math', MATH_CASES)]:
        for item in cases:
            t = truth(domain, item)
            assert local_check(domain, item, t), 'GOLDEN_REJECT ' + item
            assert not local_check(domain, item, 'WRONG_ANSWER_' + item), 'FALSE_ACCEPT ' + item
            n += 1
    print('CHECKER_SELFTEST_CLOCK', c, 'CASES', n, 'PASS TRUE_ACCEPT+FALSE_REJECT')
    print('CERTIFICATION=NONE_DOOR_GATE_ONLY BAR_ACCEPTED=False CANARY=False')

if __name__ == '__main__':
    if sys.argv[1] == 'selftest': selftest()
    elif sys.argv[1] == 'probe':
        r = run_model(sys.argv[2], sys.argv[3])
        print(json.dumps({k: v for k, v in r.items() if k != 'results'}, indent=2))
