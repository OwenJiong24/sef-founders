"""Isolated teaching specimens, Python 3.10+. No network or production data."""
import json, sqlite3, sys

def shipping(subtotal, remote):
    if type(subtotal) is not int or subtotal < 0:
        raise ValueError('invalid subtotal')
    if type(remote) is not bool:
        raise ValueError('invalid region flag')
    if remote: return 1500
    if subtotal >= 10000: return 0
    return 500

def subtotal(lines):
    total = 0
    for price, quantity in lines:
        total += price * quantity
    return total

def l11():
    assert [shipping(9999,False),shipping(10000,False),shipping(15000,True)]==[500,0,1500]
    bad_shipping=lambda subtotal,remote: 0 if subtotal>=10000 else 1500 if remote else 500
    assert bad_shipping(15000,True)==0 and 400*15==6000
    for args in [(True,False),(-1,False),(10000,None)]:
        try: shipping(*args)
        except ValueError: pass
        else: raise AssertionError(args)
    lines=[(2400,2),(1300,3)]
    def reset(lines):
        total=0
        for p,q in lines:
            total=0
            total+=p*q
        return total
    def early(lines):
        total=0
        for p,q in lines:
            total+=p*q
            return total
    assert subtotal(lines)==8700 and reset(lines)==3900 and early(lines)==4800 and early([]) is None
    def add_tag(tags):
        tags.append('sale');return tags
    original=['handmade']; result=add_tag(original)
    assert original is result and original==['handmade','sale']
    return {'shipping_cents':[500,0,1500],'wrong_remote_cents':0,'cart_totals':[8700,3900,4800],'shared_tag':original}

class Stock:
    def __init__(self, quantity): self.quantity=quantity
    def reserve(self,n):
        if type(n) is not int or n<=0 or n>self.quantity: raise ValueError('invalid reservation')
        self.quantity-=n

def l12():
    a,b=Stock(5),Stock(10);a.reserve(2);assert (a.quantity,b.quantity)==(3,10)
    alias=a;alias.reserve(1);assert a.quantity==2
    def quote(provider,grams):return provider(grams)
    flat=lambda g:500; weight=lambda g:300+2*g
    assert [quote(flat,400),quote(weight,400)]==[500,1100]
    def failure(g):raise TimeoutError('no quote')
    def bad(provider,g):
        try:return quote(provider,g)
        except TimeoutError:return 0
    def explicit(provider,g):
        try:return ('quoted',quote(provider,g))
        except TimeoutError:return ('unavailable',None)
    assert bad(failure,400)==0 and explicit(failure,400)==('unavailable',None)
    assert 4*4*800==12800 and 3000+4*500+4*1000==9000
    return {'independent_stock':[3,10],'aliased_stock':2,'quotes_cents':[500,1100],'wrong_failure':0,'explicit_failure':['unavailable',None]}

def linear(xs,key):
    count=0
    for x in xs:
        count+=1
        if x==key:return True,count
    return False,count

def binary(xs,key):
    lo,hi=0,len(xs)-1;count=0
    while lo<=hi:
        mid=(lo+hi)//2;count+=1
        if xs[mid]==key:return True,count
        if xs[mid]<key:lo=mid+1
        else:hi=mid-1
    return False,count

def l13():
    xs=list(range(1024));last=(linear(xs,1023),binary(xs,1023));missing=(linear(xs,1024),binary(xs,1024))
    assert last==((True,1024),(True,11)) and missing==((False,1024),(False,11))
    rows=[('a','SKU-01',1),('b','SKU-01',2)]
    assert len({s:v for _,s,v in rows})==1 and len({(store,s):v for store,s,v in rows})==2
    assert 10000*100000==1000000000 and 100000+10000==110000 and 20/.002==10000
    assert (100+1)*5==505 and 2*5==10
    return {'last':last,'missing':missing,'composite_key_records':2,'break_even_queries':10000}

def l14():
    # Entire database and identities are fictional, local and in memory.
    with sqlite3.connect(':memory:') as c:
        c.execute('CREATE TABLE orders (id TEXT PRIMARY KEY,buyer_id TEXT,shipped INTEGER,paid_at_seconds INTEGER)')
        c.execute('INSERT INTO orders VALUES (?,?,?,?)',('O0012','B1',0,1000000))
        body=json.loads('{"order_id":"O0012","actor_id":"B1"}')
        sql='SELECT id, buyer_id, shipped, paid_at_seconds FROM orders WHERE id=:order_id AND buyer_id=:trusted_actor_id'
        wrong=c.execute(sql,{'order_id':body['order_id'],'trusted_actor_id':body['actor_id']}).fetchone()
        right=c.execute(sql,{'order_id':body['order_id'],'trusted_actor_id':'B2'}).fetchone()
        assert wrong[0]=='O0012' and right is None
        def can_cancel(row,actor,now,window=172800):
            _,owner,shipped,paid=row
            return owner==actor and not shipped and 0<=now-paid<=window
        assert can_cancel(wrong,'B1',1172800) and not can_cancel(wrong,'B1',1172801)
        assert not can_cancel(wrong,'B2',1000000) and not can_cancel(('O0012','B1',1,1000000),'B1',1000001)
        assert not can_cancel(wrong,'B1',999999)
        config={'cancel_window_seconds':172800};effective={**config,**{'cancel_window_seconds':86400}}
        assert can_cancel(wrong,'B1',1100000,config['cancel_window_seconds']) and not can_cancel(wrong,'B1',1100000,effective['cancel_window_seconds'])
    return {'untrusted_field_found_order':True,'trusted_identity_found_order':False,'boundary_48h':True,'after_boundary':False,'override_changes_eligibility':True}
LABS={'L11-02':l11,'L12-01':l12,'L13-02':l13,'L14-01':l14}
if __name__=='__main__':
    print(sys.version.split()[0])
    for key in ([sys.argv[1]] if len(sys.argv)>1 else LABS):print(key,'PASS',json.dumps(LABS[key](),ensure_ascii=False))
