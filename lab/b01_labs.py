"""B01 additional isolated labs. Python 3.10+, standard library only."""
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import tempfile, shutil, subprocess, sys, json

def l02():
    fee = Decimal('33.33') * Decimal('0.05')
    cents = Decimal('0.01')
    each = 3 * fee.quantize(cents, rounding=ROUND_HALF_UP)
    total = (3 * fee).quantize(cents, rounding=ROUND_HALF_UP)
    assert (each, total) == (Decimal('5.01'), Decimal('5.00'))
    assert 0.1 + 0.2 != 0.3
    assert Decimal('0.1') + Decimal('0.2') == Decimal('0.3')
    missing, zero = {}, {'discount':0}
    assert 'discount' not in missing and 'discount' in zero
    def free_shipping(subtotal_cents, discount_cents, eligible):
        return eligible and (subtotal_cents - discount_cents >= 10000)
    assert [free_shipping(*x) for x in [(9999,0,True),(10000,0,True),(10001,0,True),(10000,1000,True),(15000,0,False)]] == [False,True,True,False,False]
    return {'per_item':str(each),'aggregate':str(total),'binary_sum':repr(0.1+0.2),'decimal_sum':'0.3','missing_is_zero':False,'boundary_cases':5}

def l03():
    avg = lambda miss: 2 + miss*80
    speed = lambda p,k: 1/((1-p)+p/k)
    assert avg(.05)==6 and avg(.2)==18
    assert 2+30>20 and 30+10*2<10*20
    assert abs(speed(.8,10)-100/28)<1e-12 and abs(speed(.6,4)-1/.55)<1e-12
    return {'cache_ns':[avg(.05),avg(.2)],'one_gpu_ms':32,'ten_gpu_ms':50,'ten_cpu_ms':200,'speedup':[round(speed(.8,10),3),round(speed(.6,4),3)]}

def l04():
    with tempfile.TemporaryDirectory(prefix='sef-l04-') as temp:
        source=Path(temp)/'source.py'; artifact=Path(temp)/'release.py'
        source.write_text('print("v1")\n');shutil.copyfile(source,artifact)
        run=lambda p:subprocess.check_output([sys.executable,str(p)],text=True,timeout=5).strip()
        source.write_text('print("v2")\n')
        before=[run(source),run(artifact)];assert before==['v2','v1']
        shutil.copyfile(source,artifact);after=run(artifact);assert after=='v2'
        return {'source_and_release_before':before,'release_after':after}

def l05():
    def adapter(record, field):
        if record.get('currency') != 'USD' or type(record.get(field)) is not int or record[field] < 0:
            raise ValueError('invalid or unsupported quote')
        return {'amount_minor':record[field],'currency':record['currency']}
    a=adapter({'fee':850,'currency':'USD'},'fee')
    b=adapter({'cost':850,'currency':'USD'},'cost')
    b_new=adapter({'charge':850,'currency':'USD'},'charge')
    assert a==b==b_new=={'amount_minor':850,'currency':'USD'}
    rejected=0
    for bad in [{'currency':'USD'},{'fee':850,'currency':'EUR'}]:
        try: adapter(bad,'fee')
        except ValueError: rejected+=1
        else: raise AssertionError('invalid quote accepted')
    assert rejected==2
    assert 6*4*300-(4000+6*300)==1400
    return {'stable_contract':a,'invalid_quotes_rejected':rejected,'six_change_saving_usd':1400}

LABS={'L02-02':l02,'L03-01':l03,'L04-02':l04,'L05-02':l05}
if __name__=='__main__':
    print(sys.version.split()[0])
    for k in ([sys.argv[1]] if len(sys.argv)>1 else LABS):
        print(k,'PASS',json.dumps(LABS[k](),ensure_ascii=False))
