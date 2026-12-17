"""Offline, synthetic data only; no production connections. Python standard library."""
import sqlite3, sys
from contextlib import closing

def snapshot():
 with closing(sqlite3.connect(':memory:')) as db:
  db.executescript('''CREATE TABLE products(id INTEGER PRIMARY KEY, price INTEGER);
   CREATE TABLE items(id INTEGER PRIMARY KEY, product_id INTEGER, qty INTEGER, unit_cents INTEGER);
   INSERT INTO products VALUES(1,5000); INSERT INTO items VALUES(1,1,2,5000);
   UPDATE products SET price=7000 WHERE id=1;''')
  current=db.execute('SELECT SUM(i.qty*p.price) FROM items i JOIN products p ON p.id=i.product_id').fetchone()[0]
  stored=db.execute('SELECT SUM(qty*unit_cents) FROM items').fetchone()[0]
  db.execute('UPDATE items SET unit_cents=6000 WHERE id=1')
  edited=db.execute('SELECT SUM(qty*unit_cents) FROM items').fetchone()[0]
  assert (current,stored,edited)==(14000,10000,12000)
  return dict(current=current,snapshot=stored,unprotected_snapshot_after_edit=edited)

def constraints():
 with closing(sqlite3.connect(':memory:')) as db:
  db.executescript('''PRAGMA foreign_keys = ON;
CREATE TABLE orders (
  id INTEGER PRIMARY KEY,
  merchant_id INTEGER NOT NULL,
  order_no TEXT NOT NULL,
  UNIQUE(merchant_id, order_no),
  UNIQUE(merchant_id, id)
);
CREATE TABLE items (
  id INTEGER PRIMARY KEY,
  merchant_id INTEGER NOT NULL,
  order_id INTEGER NOT NULL,
  qty INTEGER NOT NULL CHECK(qty > 0),
  unit_cents INTEGER NOT NULL CHECK(unit_cents >= 0),
  FOREIGN KEY(merchant_id, order_id)
    REFERENCES orders(merchant_id, id)
);
INSERT INTO orders VALUES(1,10,'001'),(2,20,'001');
INSERT INTO items VALUES(1,10,1,2,5000);
CREATE TABLE weak(qty INTEGER CHECK(qty>0));
INSERT INTO weak VALUES(NULL);
''')
  bad=[('duplicate','INSERT INTO orders VALUES(3,10,\'001\')'),('orphan','INSERT INTO items VALUES(2,10,999,1,100)'),('mismatch','INSERT INTO items VALUES(2,20,1,1,100)'),('missing_qty','INSERT INTO items VALUES(2,10,1,NULL,100)')]
  rejected=[]
  for name,sql in bad:
   try: db.execute(sql)
   except sqlite3.IntegrityError: rejected.append(name)
  assert rejected==[x[0] for x in bad]
  assert db.execute('SELECT COUNT(*) FROM weak WHERE qty IS NULL').fetchone()[0]==1
  assert db.execute('PRAGMA foreign_keys').fetchone()[0]==1
  assert db.execute('PRAGMA foreign_key_check').fetchall()==[]
  idx=db.execute('PRAGMA index_list(orders)').fetchall(); assert len(idx)==2
  return dict(rejected=rejected,check_only_allows_null=True,order_unique_indexes=len(idx),foreign_key_check='clean')

def queries():
 with closing(sqlite3.connect(':memory:')) as db:
  db.executescript('''CREATE TABLE sellers(id TEXT PRIMARY KEY);
CREATE TABLE orders(id TEXT PRIMARY KEY,seller_id TEXT,total_cents INTEGER,status TEXT);
CREATE TABLE items(id INTEGER PRIMARY KEY,order_id TEXT,qty INTEGER);
CREATE TABLE payment_events(id INTEGER PRIMARY KEY,order_id TEXT);
INSERT INTO sellers VALUES('A'),('B'),('C');
INSERT INTO orders VALUES('O1','A',10000,'paid'),('O2','A',10000,'paid'),('O3','B',5000,'pending'),('O4','C',2000,NULL);
INSERT INTO items VALUES(1,'O1',1),(2,'O1',1),(3,'O2',1);
INSERT INTO payment_events VALUES(1,'O1'),(2,'O1'),(3,'O1'),(4,'O2');''')
  one=lambda sql: db.execute(sql).fetchone()[0]
  true=one("SELECT SUM(total_cents) FROM orders WHERE status='paid'")
  j=" FROM orders o JOIN items i ON i.order_id=o.id JOIN payment_events p ON p.order_id=o.id WHERE o.status='paid'"
  wrong=one('SELECT SUM(o.total_cents)'+j); distinct=one('SELECT SUM(DISTINCT o.total_cents)'+j)
  pre=db.execute('''WITH item_stats AS (SELECT order_id,SUM(qty) AS units FROM items GROUP BY order_id),payment_stats AS (SELECT order_id,COUNT(*) AS events FROM payment_events GROUP BY order_id)
SELECT o.id,o.total_cents,COALESCE(i.units,0),COALESCE(p.events,0) FROM orders o LEFT JOIN item_stats i ON i.order_id=o.id LEFT JOIN payment_stats p ON p.order_id=o.id WHERE o.status='paid' ORDER BY o.id''').fetchall()
  left=db.execute("SELECT s.id,COUNT(o.id),COUNT(*) FROM sellers s LEFT JOIN orders o ON o.seller_id=s.id AND o.status='paid' GROUP BY s.id ORDER BY s.id").fetchall()
  after=db.execute("SELECT s.id,COUNT(o.id) FROM sellers s LEFT JOIN orders o ON o.seller_id=s.id WHERE o.status='paid' GROUP BY s.id").fetchall()
  nulls=(one('SELECT COUNT(*) FROM orders WHERE status=NULL'),one('SELECT COUNT(*) FROM orders WHERE status IS NULL'))
  bound=db.execute('SELECT id FROM orders WHERE seller_id=? AND id=?',('A',"O1' OR 1=1 --")).fetchall()
  assert (true,wrong,distinct)==(20000,70000,10000)
  assert pre==[('O1',10000,2,3),('O2',10000,1,1)] and sum(x[1] for x in pre)==true
  assert left==[('A',2,2),('B',0,1),('C',0,1)] and after==[('A',2)] and nulls==(0,1) and bound==[]
  return dict(correct=true,fanout=wrong,distinct_amount=distinct,preaggregated=pre,left_join=left,where_filtered=after,null_counts=nulls,bound_literal_matches=len(bound))
LABS={'L15-01':snapshot,'L16-01':constraints,'L17-01':queries}
if __name__=='__main__':
 for k in (sys.argv[1:] or LABS): print(k,'PASS',LABS[k]())
