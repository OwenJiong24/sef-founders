"""Offline teaching experiments; not production checkout or security validation."""
import sqlite3,sys,tempfile,threading
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
from contextlib import closing

def states():
 # Single order, fixed currency/account; payment object is a trusted fixture.
 def model():return {'state':'W','events':{},'cases':[],'payments':{},'observations':[],'paid':0}
 def apply(m,e,kind,amount=0,authorized=True,object_id='pay-1'):
  if not authorized:return 'denied'
  payload=(kind,amount,object_id if kind=='pay' else None)
  def finish(result):
   m['observations'].append((e,payload,result));return result
  if e in m['events']:return finish('duplicate' if m['events'][e]==payload else 'conflict')
  s=m['state']
  if kind=='pay' and amount==4000:
   if object_id in m['payments']:
    m['events'][e]=payload
    return finish('same-payment')
   m['payments'][object_id]=amount
   m['paid']+=amount  # observed captures, not authorization to fulfill twice
   if s=='W':m['state']='P'
   elif s=='C' and len(m['payments'])==1:m['cases'].append(('late-payment',object_id))
   else:m['cases'].append(('extra-payment',object_id))
  elif kind=='cancel' and s=='W':m['state']='C'
  elif kind=='ship' and s=='P':m['state']='S'
  else:return finish('illegal')
  m['events'][e]=payload;return finish('accepted')
 a=model();assert apply(a,'e1','pay',4000)=='accepted'
 assert apply(a,'e1','pay',4000)=='duplicate';assert apply(a,'e1','pay',3000)=='conflict'
 assert apply(a,'e1b','pay',4000)=='same-payment' and a['paid']==4000
 assert apply(a,'e2','ship',authorized=False)=='denied';assert a['state']=='P'
 assert apply(a,'e2','ship')=='accepted'
 assert apply(a,'e1c','pay',4000)=='same-payment' and a['state']=='S'
 assert apply(a,'e6','pay',4000,object_id='pay-2')=='accepted'
 assert a['paid']==8000 and a['state']=='S' and a['cases']==[('extra-payment','pay-2')]
 b=model();assert apply(b,'e3','cancel')=='accepted';assert apply(b,'e4','pay',4000)=='accepted'
 assert apply(b,'e4b','pay',4000)=='same-payment'
 assert apply(b,'e7','pay',4000,object_id='pay-2')=='accepted'
 assert b['state']=='C' and b['paid']==8000 and b['cases']==[('late-payment','pay-1'),('extra-payment','pay-2')]
 assert apply(b,'e5','ship')=='illegal'
 assert len(a['observations'])==7 and a['events']['e1']==('pay',4000,'pay-1')
 return {'duplicate':'no change','conflict':'detected','unauthorized':'denied','same_object_cents':4000,'distinct_objects_cents':a['paid'],'late_state':b['state'],'late_cases':b['cases']}

def invariants():
 C=4000;F=0;pending={};done=set()
 def capacity():return C-F-sum(pending.values())
 def check():assert 0<=F<=C and 0<=capacity()<=C and all(v>0 for v in pending.values())
 def reserve(key,amount):
  if key in pending or key in done or amount<=0 or amount>capacity():return False
  pending[key]=amount;check();return True
 def confirm(key,success):
  nonlocal F
  if key not in pending:return False
  a=pending.pop(key);F+=a if success else 0;done.add(key);check();return True
 assert reserve('A',3000);assert not reserve('B',3000);unknown=capacity();assert unknown==1000
 assert confirm('A',True);assert not confirm('A',True);assert capacity()==1000
 assert reserve('B',1000);assert capacity()==0;assert confirm('B',False);assert capacity()==1000
 shares=[100//3]*3
 for i in range(100-sum(shares)):shares[i]+=1
 assert shares==[34,33,33] and sum(shares)==100 and sum(100-x for x in shares)==200
 return {'unknown_available':unknown,'confirmed':F,'available_after_failure':capacity(),'discounts':shares,'net':200}

def concurrency():
 # Force a stale-read schedule, no claim of reproducing an actual DB race.
 stock=1;a=b=stock;orders=[]
 for who,read in [('A',a),('B',b)]:
  if read>=1:stock=read-1;orders.append(who)
 assert stock==0 and len(orders)==2
 db=sqlite3.connect(':memory:');db.executescript('CREATE TABLE inventory(sku TEXT PRIMARY KEY, available INTEGER NOT NULL CHECK(available>=0), version INTEGER NOT NULL); INSERT INTO inventory VALUES (\'mug\',1,7); CREATE TABLE orders(id TEXT PRIMARY KEY);');
 def buy(who):
  with db:
   n=db.execute('UPDATE inventory SET available=available-1, version=version+1 WHERE sku=? AND available>=1 AND version=?',('mug',7)).rowcount
   if n:db.execute('INSERT INTO orders VALUES (?)',(who,))
  return n
 counts=[buy('A'),buy('B')];assert counts==[1,0]; assert db.execute('SELECT count(*) FROM orders').fetchone()[0]==1
 assert db.execute('SELECT available,version FROM inventory').fetchone()==(0,8);db.close()
 # Separate connections with a barrier: both observe v7 before either writes.
 with tempfile.TemporaryDirectory() as tmp:
  path=Path(tmp)/'race.db'
  with closing(sqlite3.connect(path)) as setup, setup:
   setup.executescript("CREATE TABLE stock (id INTEGER PRIMARY KEY, quantity INTEGER NOT NULL CHECK(quantity>=0), version INTEGER NOT NULL); INSERT INTO stock VALUES (1,1,7); CREATE TABLE sale (id TEXT PRIMARY KEY);")
  barrier=threading.Barrier(2,timeout=10)
  def worker(who):
   with closing(sqlite3.connect(path,timeout=10)) as conn, conn:
    old=conn.execute('SELECT quantity,version FROM stock WHERE id=1').fetchone()
    barrier.wait();assert old==(1,7)
    n=conn.execute('UPDATE stock SET quantity=quantity-1,version=version+1 WHERE id=1 AND quantity>=1 AND version=?',(old[1],)).rowcount
    if n:conn.execute('INSERT INTO sale VALUES (?)',(who,))
    return n
  with ThreadPoolExecutor(max_workers=2) as pool:actual=sorted(pool.map(worker,['A','B']))
  with closing(sqlite3.connect(path)) as check:
   assert actual==[0,1] and check.execute('SELECT COUNT(*) FROM sale').fetchone()[0]==1
   assert check.execute('SELECT quantity,version FROM stock').fetchone()==(0,8)
 # Snapshot write-skew model, not actual SQLite isolation behavior.
 snap={'A':True,'B':True};after=snap.copy()
 if snap['B']:after['A']=False
 if snap['A']:after['B']=False
 assert not any(after.values())
 # Illustrate the lock order precondition for this two-resource model.
 opposite=[('X','Y'),('Y','X')]; common=[tuple(sorted(r)) for r in opposite]
 assert opposite[0]==opposite[1][::-1] and common[0]==common[1]
 return {'stale_orders':len(orders),'conditional_affected':counts,'safe_orders':1,'two_connection_affected_sorted':actual,'write_skew_on_call':sum(after.values()),'common_order':common[0]}
LABS={'L21-02':states,'L22-02':invariants,'L24-02':concurrency}
if __name__=='__main__':
 for k in ([sys.argv[1]] if len(sys.argv)>1 else LABS):print(k,'PASS',LABS[k]())
