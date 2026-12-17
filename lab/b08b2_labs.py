"""Offline synthetic audit and causal-diagnosis specimens; Python 3.10+."""
import ast
import hashlib
import runpy
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

ENTRY_POINTS = ('new_api', 'seller_portal', 'legacy_task')
# All three are synthetic seller-role entry points.
# Use independent ownership fixture and fresh ledger for every invocation.
BAD = '''def write(ledger):
    ledger.append(6000)
    return True

def new_api(actor, owner, ledger):
    return write(ledger) if actor == owner else False

def seller_portal(actor, owner, ledger):
    return write(ledger) if actor == owner else False

def helper(ledger):
    return write(ledger)

def legacy_task(actor, owner, ledger):
    return helper(ledger)
'''
# Same synthetic entry contract, repaired legacy route.
GOOD = BAD.replace('return helper(ledger)', 'return helper(ledger) if actor == owner else False')

def direct_scan(source):
    return sorted(n.name for n in ast.parse(source).body
                  if isinstance(n, ast.FunctionDef) and n.name in ENTRY_POINTS
                  and any(isinstance(c, ast.Call) and isinstance(c.func, ast.Name)
                          and c.func.id == 'write' for c in ast.walk(n)))

def observe(path):
    ns = runpy.run_path(str(path))
    failures = []
    passed = 0
    for name in ENTRY_POINTS:
        for actor, expected in [('store_A', (True, [6000])), ('store_B', (False, []))]:
            ledger = []
            result = ns[name](actor, 'store_A', ledger)
            if (result, ledger) == expected:
                passed += 1
            else:
                failures.append((name, actor, result, tuple(ledger)))
    return passed, failures

def lab41():
    with TemporaryDirectory() as d:
        p = Path(d)/'candidate.py'
        p.write_text(BAD, encoding='utf-8')
        old_digest = hashlib.sha256(p.read_bytes()).hexdigest()
        direct = direct_scan(BAD)
        bad_pass, failures = observe(p)
        assert direct == ["new_api", "seller_portal"]
        assert bad_pass == 5 and failures == [('legacy_task','store_B',True,(6000,))]
        # Route all public functions through the same guard, including the indirect path.
        fixed = '''def write(ledger):\n    ledger.append(6000)\n    return True\n\ndef guarded(actor, owner, ledger):\n    return write(ledger) if actor == owner else False\n\n'''
        fixed += '\n'.join(f'def {name}(actor, owner, ledger):\n    return guarded(actor, owner, ledger)\n' for name in ENTRY_POINTS)
        p.write_text(fixed, encoding='utf-8')
        new_digest = hashlib.sha256(p.read_bytes()).hexdigest()
        good_pass, good_failures = observe(p)
        assert good_pass == 6 and not good_failures and old_digest != new_digest
        return {'inventory':len(ENTRY_POINTS),'direct_calls':direct,'old_pass':bad_pass,'old_failure':failures,'new_pass':good_pass,'old_digest_matches_new':old_digest == new_digest}

def lab42():
    # A provider ledger maps idempotency key to (business operation, cents).
    # The first response is lost after the effect. The second response arrives.
    def scenario(rekey=False, duplicate_local=False):
        provider, local = {}, []
        business = 'refund-A'
        def send(key):
            item = (business, 6000)
            if key in provider:
                assert provider[key] == item
            else:
                provider[key] = item
            return item
        send('key-1')  # effect, response deliberately discarded
        reply = send('key-2' if rekey else 'key-1')
        local.append(reply)
        if duplicate_local:
            local.append(reply)
        external = [v for v in provider.values() if v[0] == business]
        internal = [v for v in local if v[0] == business]
        return (sum(v[1] for v in external),sum(v[1] for v in internal),len(external),len(internal))
    a,b,c = scenario(rekey=True),scenario(),scenario(duplicate_local=True)
    assert a==(12000,6000,2,1) and b==(6000,6000,1,1) and c==(6000,12000,1,2)
    def finding(row):
        return ('provider_duplicate' if row[2]>1 else 'local_duplicate' if row[3]>1 else 'one_each')
    assert [finding(x) for x in (a,b,c)]==['provider_duplicate','one_each','local_duplicate']
    return {'new_id':a,'stable_id':b,'duplicate_local':c,'diagnoses':[finding(x) for x in (a,b,c)]}

LABS={'L41-02':lab41,'L42-02':lab42}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS:
        print(k, LABS[k]())
