"""L56-02: exact TCO and isolated SQLite/JSON migration. No network."""
import sys, json, sqlite3, tempfile
from pathlib import Path
from fractions import Fraction as F

def lab56():
    params={'B':(24000,1200,F(1,100)),'S':(4000,400,F(8,100)),'O':(10000,800,F(3,100))}
    def cost(k,q):
        initial,fixed,unit=params[k]; return initial+24*(fixed+unit*q)
    def cross(a,b):
        i,j,u=params[a]; x,y,v=params[b]; return F(x-i+24*(y-j),24*(u-v))
    assert [cost(k,10000) for k in 'BSO']==[55200,32800,36400]
    assert [cost(k,50000) for k in 'BSO']==[64800,109600,65200]
    assert [cross('S','O'),cross('S','B'),cross('O','B')]==[13000,F(70000,3),F(147500,3)]
    assert [min(params,key=lambda k:cost(k,q)) for q in (10000,20000,50000)]==['S','O','B']
    assert cost('S',10000)+F(1,5)*18000==cost('O',10000)
    with tempfile.TemporaryDirectory() as td:
        with sqlite3.connect(Path(td)/'source.db') as src, sqlite3.connect(Path(td)/'target.db') as dst:
            schema='CREATE TABLE orders(id TEXT PRIMARY KEY, buyer TEXT NOT NULL, cents INTEGER NOT NULL, currency TEXT NOT NULL, status TEXT NOT NULL)'
            src.execute(schema); dst.execute(schema)
            src.executemany('INSERT INTO orders VALUES (?,?,?,?,?)',[('A','U1',6000,'USD','paid'),('B','U2',5000,'USD','paid')]); src.commit()
            expected=src.execute('SELECT * FROM orders ORDER BY id').fetchall()
            export=Path(td)/'export.json'; export.write_text(json.dumps(expected))
            def ingest(rows):
                with dst:
                    dst.executemany('INSERT INTO orders VALUES (?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET buyer=excluded.buyer,cents=excluded.cents,currency=excluded.currency,status=excluded.status',rows)
            bad=json.loads(export.read_text());bad[0][2],bad[1][2]=bad[1][2],bad[0][2]
            ingest(bad)
            aggregate=dst.execute('SELECT COUNT(*),SUM(cents) FROM orders').fetchone()
            mismatch=[a[0] for a,b in zip(expected,dst.execute('SELECT * FROM orders ORDER BY id')) if a!=b]
            assert aggregate==(2,11000) and mismatch==['A','B']
            ingest(json.loads(export.read_text())); ingest(json.loads(export.read_text()))
            assert dst.execute('SELECT * FROM orders ORDER BY id').fetchall()==expected
            assert dst.execute('SELECT COUNT(*) FROM orders').fetchone()==(2,)
        src.close(); dst.close()
    return {'cost_10k':[int(cost(k,10000)) for k in 'BSO'],'cost_50k':[int(cost(k,50000)) for k in 'BSO'],'crossovers':[round(float(cross(a,b)),2) for a,b in [('S','O'),('S','B'),('O','B')]],'expected_exit':3600,'bad_aggregate':aggregate,'mismatched_ids':mismatch,'corrected_rows':2,'repeat_rows':2}
LABS={'L56-02':lab56}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS:print(k,LABS[k]())
