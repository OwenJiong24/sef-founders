"""Offline, deterministic teaching experiments. Python >=3.10, standard library only.
Predict before running; use output to explain mechanism. No actual network or payment calls.
"""
import json,sys,tempfile,shutil
from pathlib import Path
from html.parser import HTMLParser
from decimal import Decimal

def l06():
    # Both histories have the same observed client result; authoritative ledger differs.
    def simulate(delivered):
        ledger={}
        if delivered: ledger['pay-1']=2400
        return 'timeout',ledger
    a,b=simulate(False),simulate(True)
    assert a[0]==b[0] and a[1]!=b[1]
    for _,ledger in (a,b):
        ledger.setdefault('pay-1',2400)
        assert sum(ledger.values())==2400
    assert 40+120+160+300+80==700
    return {'same_client_observation':'timeout','possible_prior_ledger_amounts':[0,2400],'deduplicated_retry_amount_minor':2400,'serial_ms':700}

class Text(HTMLParser):
    def __init__(self):super().__init__();self.data=[]
    def handle_data(self,data):self.data.append(data)
def l07():
    shell='<main id="app"></main>'
    static='<main><h1>Blue mug</h1><p>$24.00</p></main>'
    a,b=Text(),Text();a.feed(shell);b.feed(static)
    assert a.data==[] and b.data==['Blue mug','$24.00']
    price_at_generation,price_at_checkout=2400,2600
    assert price_at_generation!=price_at_checkout
    assert (Decimal('1.2')-Decimal('0.2'))*8/8==1
    return {'shell_text':a.data,'static_text':b.data,'price_minor':[price_at_generation,price_at_checkout],'ideal_transfer_saving_seconds':1}

def l08():
    order={'buyer':'b1','seller':'s1','paid_hours':36,'shipped':False}
    def allowed(actor,body):
        # The supplied body is not an identity source.
        role,identity=actor
        own=(role=='buyer' and identity==order['buyer']) or (role=='seller' and identity==order['seller'])
        if not own:return 'forbidden'
        return 'accepted' if not order['shipped'] and order['paid_hours']<=48 else 'policy_denied'
    results=[allowed(('buyer','b1'),{}),allowed(('seller','s1'),{}),allowed(('buyer','b2'),{'buyer':'b1','is_admin':True})]
    assert results==['accepted','accepted','forbidden']
    order['shipped']=True;assert allowed(('seller','s1'),{})=='policy_denied'
    assert 1800+6*(200+3*50)==3900
    return {'role_results':results,'shipped':'policy_denied','first_year_shared_cost_usd':3900}

def l09():
    seen={}
    def submit(actor,key,amount):
        k=(actor,key)
        if k in seen and seen[k]!=amount:return 'conflict'
        seen.setdefault(k,amount)
        return 'accepted'
    assert submit('buyer','r1',2400)=='accepted'
    assert submit('buyer','r1',2400)=='accepted'
    assert submit('buyer','r1',2500)=='conflict'
    assert sum(seen.values())==2400
    response={'amount_minor':2400,'currency':'USD','status':'pending'}
    extended={**response,'new_field':'ok'}
    strict=lambda r:set(r)==set(response)
    tolerant=lambda r:set(response)<=set(r)
    assert not strict(extended) and tolerant(extended)
    return {'effect_minor':2400,'different_amount':'conflict','strict_additive_compatible':False,'tolerant_additive_compatible':True}

def l10():
    with tempfile.TemporaryDirectory(prefix='sef-l10-') as d:
        root=Path(d); app=root/'app'; app.mkdir(); store=root/'persistent';store.mkdir()
        (app/'tmp.txt').write_text('ephemeral');(store/'picture.txt').write_text('persisted')
        shutil.rmtree(app);assert not (app/'tmp.txt').exists() and (store/'picture.txt').read_text()=='persisted'
    # Deliberately unsafe in-memory cache, no network or real customer data.
    cache={}
    def bad_read(identity):return cache.setdefault('/account/orders',f'orders:{identity}')
    assert bad_read('A')==bad_read('B')=='orders:A'
    def private_read(identity):return f'orders:{identity}' # do not use shared cache
    assert private_read('A')!=private_read('B')
    assert 200+10*60==800 and 450+3*60==630
    return {'ephemeral_removed':True,'persistent_retained':True,'unsafe_cache_leak_simulated':True,'private_cache_bypassed':True,'costs_usd':[800,630]}
LABS={'L06-01':l06,'L07-01':l07,'L08-01':l08,'L09-02':l09,'L10-01':l10}
if __name__=='__main__':
    print(sys.version.split()[0])
    for key in ([sys.argv[1]] if len(sys.argv)>1 else LABS):print(key,'PASS',json.dumps(LABS[key](),ensure_ascii=False))
