"""Isolated standard-library micro-labs. Run all: python lab/labs.py; select by ID. No network or production data."""
import sqlite3, tempfile, pathlib, hashlib, hmac, math, json, sys, subprocess
from decimal import Decimal, ROUND_HALF_UP
LABS={}
def lab(id,zh,en):
 def wrap(fn):LABS[id]=(fn,zh,en);return fn
 return wrap
@lab('L02-01','阈值的业务定义：先预测三个价格是否免运。','Predict free shipping at three threshold prices.')
def l02():
 vals=[9999,10000,10001]; actual=[n>=10000 for n in vals];assert actual==[False,True,True];return actual
@lab('L04-01','源码与运行副本：修改源文本后，旧快照是否改变？','Does editing source change an already captured snapshot?')
def l04():
 src={'version':1};running=src.copy();src['version']=2;assert running['version']==1;return running,src
@lab('L05-01','复杂度：比较10和20模块潜在的无向连接数。','Compare potential undirected connections for 10 and 20 modules.')
def l05():
 n=[10,20];out=[i*(i-1)//2 for i in n];assert out==[45,190];return out
@lab('L09-01','契约变更：旧客户端能否接受删掉字段的响应？','Can an old client accept a response with a required field removed?')
def l09():
 def validate(response):return isinstance(response.get('cents'),int)
 out=[validate({'cents':100,'currency':'USD'}),validate({'amount':100})];assert out==[True,False];return out
@lab('L11-01','条件分支：折扣逻辑在门槛处发生什么？','Predict discount at the boundary.')
def l11():
 def f(n):return n-100 if n>=1000 else n
 out=[f(999),f(1000),f(1001)];assert out==[999,900,901];return out
@lab('L13-01','搜索代价：比较顺序查找末尾元素与字典查找的语义。','Compare sequential search at the tail with a dictionary lookup (not a benchmark).')
def l13():
 rows=list(range(1000));steps=0
 for x in rows:
  steps+=1
  if x==999:break
 idx={x:x for x in rows};assert steps==1000 and idx[999]==999;return steps,idx[999]
@lab('L15-02','关系模型：一个客户对应几张订单？','Count orders per customer using a join.')
def l15():
 with sqlite3.connect(':memory:') as db:
  db.executescript("create table c(id int);create table o(cid int);insert into c values(1),(2);insert into o values(1),(1);")
  out=db.execute('select c.id,count(o.cid) from c left join o on c.id=o.cid group by c.id order by c.id').fetchall();assert out==[(1,2),(2,0)];return out
@lab('L16-02','约束：重复主键应被拒绝。','A duplicate primary key must be rejected.')
def l16():
 with sqlite3.connect(':memory:') as db:
  db.execute('create table t(id integer primary key)');db.execute('insert into t values(1)')
  try:db.execute('insert into t values(1)')
  except sqlite3.IntegrityError:return 'duplicate rejected'
  raise AssertionError('constraint failed')
@lab('L17-02','SQL聚合：空值与零有何差别？','Compare NULL with zero in SQL aggregates.')
def l17():
 with sqlite3.connect(':memory:') as db:
  db.executescript('create table t(n int);insert into t values(null),(0),(5);');out=db.execute('select count(*),count(n),sum(n),avg(n) from t').fetchone();assert out==(3,2,5,2.5);return out
@lab('L18-02','索引：观察 SQLite 查询计划变化，不把计划当耗时。','Inspect SQLite query-plan changes; a plan is not elapsed time.')
def l18():
 with sqlite3.connect(':memory:') as db:
  db.execute('create table t(k int)');db.executemany('insert into t values(?)',[(i,) for i in range(100)]);a=db.execute('explain query plan select * from t where k=42').fetchall();db.execute('create index ix on t(k)');b=db.execute('explain query plan select * from t where k=42').fetchall();assert 'SCAN' in a[0][3] and 'INDEX' in b[0][3];return a[0][3],b[0][3]
@lab('L19-02','备份恢复：删除原表后从独立内存副本查询。','Query a separate backup after dropping the original table.')
def l19():
 a=sqlite3.connect(':memory:');b=sqlite3.connect(':memory:');a.executescript('create table t(n int);insert into t values(9);');a.backup(b);a.execute('drop table t');out=b.execute('select n from t').fetchone();a.close();b.close();assert out==(9,);return out
@lab('L20-02','缓存：源变化后缓存值是否自动变化？','Does changing the source automatically update a cached value?')
def l20():
 src={'price':100};cache=src.copy();src['price']=120;assert cache['price']==100;return src,cache
@lab('L21-01','状态机：已退款订单能否再次发货？','Can a refunded order transition directly to shipped?')
def l21():
 transitions={'paid':{'shipped','refunded'},'refunded':set()};assert 'shipped' not in transitions['refunded'];return sorted(transitions['paid'])
@lab('L22-01','舍入：比较逐项与汇总后舍入。','Compare per-line and aggregate rounding.')
def l22():
 round2=lambda x:x.quantize(Decimal('.01'),rounding=ROUND_HALF_UP);tax=Decimal('.005');a=3*round2(tax);b=round2(3*tax);assert a==Decimal('.03') and b==Decimal('.02');return str(a),str(b)
@lab('L24-01','超卖：模拟两次读同一库存，再比较条件更新。','Simulate two stale reads versus a conditional update.')
def l24():
 stock=1;reads=[stock,stock];sold=sum(r>=1 for r in reads);assert sold==2
 with sqlite3.connect(':memory:') as db:
  db.executescript('create table s(n int);insert into s values(1);'); counts=[db.execute('update s set n=n-1 where n>=1').rowcount for _ in range(2)];assert counts==[1,0];return sold,counts
@lab('L26-01','幂等：两个相同标识的模拟退款只记一次。','Record a simulated refund once per operation ID.')
def l26():
 seen={};requests=[('R1',500),('R1',500),('R2',200)]
 for k,n in requests:
  if k in seen:assert seen[k]==n
  else:seen[k]=n
 assert sum(seen.values())==700;return seen
@lab('L26-03','事务发件箱：失败后订单和事件同时回滚。','Roll back the order and its outbox event together.')
def l26b():
 with sqlite3.connect(':memory:') as db:
  db.executescript('create table o(id int);create table e(id int);');db.execute('begin');db.execute('insert into o values(1)');db.execute('insert into e values(1)');db.rollback();out=[db.execute(f'select count(*) from {t}').fetchone()[0] for t in ['o','e']];assert out==[0,0];return out
@lab('L32-01','兼容性：旧版读取新增字段的对象，比较删字段。','Compare an additive change with removing a required field.')
def l32():
 def old(o):return o['name']
 assert old({'name':'A','sku':1})=='A'
 try:old({'sku':1})
 except KeyError:return 'additive example passed; removal failed'
 raise AssertionError()
@lab('L38-01','规格错误：错误函数是否可能通过错误期望值？','Can an incorrect function pass a test with a bad oracle?')
def l38():
 f=lambda x:x*2;test=f(3)==6;spec=f(3)==9;assert test and not spec;return test,spec
@lab('L40-01','覆盖率：同一路径的测试无法覆盖边界值。','A passing path test can miss a boundary value.')
def l40():
 f=lambda n:n>100;assert f(101);assert not f(100);return '101 passes; 100 violates intended >=100 rule'
@lab('L44-01','资源归属：登录成功后仍检查资源所有者。','Authentication does not bypass resource-ownership checks.')
def l44():
 can=lambda user,order:user==order['owner'];out=[can('A',{'owner':'A'}),can('B',{'owner':'A'})];assert out==[True,False];return out
@lab('L46-01','签名完整性：模拟共享密钥校验消息变化。','Verify a changed message fails a simulated HMAC check.')
def l46():
 key=b'lab-only';sig=hmac.digest(key,b'order 1','sha256');out=[hmac.compare_digest(sig,hmac.digest(key,m,'sha256')) for m in [b'order 1',b'order 2']];assert out==[True,False];return out
@lab('L49-01','分位数：少量慢请求对均值和尾延迟的影响。','Compute a mean and nearest-rank p95 for slow-tail data.')
def l49():
 x=sorted([100]*94+[2000]*6);p=x[math.ceil(.95*len(x))-1];avg=sum(x)/len(x);assert p==2000 and avg==214;return avg,p
@lab('L50-01','排队模型：观察简化 M/M/1 等待随负载上升。','Compare mean sojourn time in an ideal M/M/1 model.')
def l50():
 mu=100;out=[round(1/(mu-l),3) for l in (50,80,95)];assert out==[.02,.05,.2];return out
@lab('L52-01','错误预算：30天按99.9%可用性计算。','Compute a 30-day 99.9% time-based error budget.')
def l52():
 mins=30*24*60*.001;assert abs(mins-43.2)<1e-9;return mins
@lab('L55-01','技术投资：折现两年每年8千与初始2万成本。','Discount two annual $8k savings against $20k initial cost.')
def l55():
 npv=-20000+8000/1.1+8000/1.1**2;assert round(npv)==-6116;return round(npv,2)
@lab('L63-01','模型预算：比较调用数与每次成本。','Compare model call count and unit cost.')
def l63():
 out=10000*.03;assert out==300;return out
@lab('L66-01','任务依赖：并行分支的关键路径。','Compute the critical path of a simple fork/join.')
def l66():
 a,b,c,d=2,5,3,1;out=a+max(b,c)+d;assert out==8;return out
@lab('L67-01','相关错误：独立错率与完全共同错误。','Compare independent errors with a perfectly shared error.')
def l67():
 p=.1;out=[p*p,p];assert abs(out[0]-.01)<1e-12 and out[1]==.1;return out
@lab('L69-01','决策瓶颈：生产10项但每天审批4项，五天积压多少？','Ten produced and four approved daily: backlog after five days?')
def l69():
 n=0
 for day in range(5):n+=10-4
 assert n==30;return n
if __name__=='__main__':
 aliases={'L15-01': 'L15-02', 'L16-01': 'L16-02', 'L17-01': 'L17-02', 'L18-01': 'L18-02', 'L19-01': 'L19-02', 'L20-01': 'L20-02', 'L26-02': 'L26-03'}
 ids=[aliases.get(k,k) for k in sys.argv[1:]] or list(LABS)
 for k in ids:
  f,_,_=LABS[k];print(k,'PASS',f())
 print(f'{len(ids)} micro-labs passed')
