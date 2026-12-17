"""L65-02: deterministic organizational-memory specimen; not production authorization."""
import hashlib
import json
import sqlite3
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from fractions import Fraction


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def lab65():
    with TemporaryDirectory() as temp:
        root = Path(temp)
        con = sqlite3.connect(root / 'memory.db')
        con.execute('CREATE TABLE policy(id TEXT PRIMARY KEY, scope TEXT, state TEXT, authorized INTEGER, start TEXT, end TEXT, supersedes TEXT, value INTEGER)')
        con.executemany('INSERT INTO policy VALUES(?,?,?,?,?,?,?,?)', [
            ('D17','orders','approved',1,'2026-01-01','2027-01-01',None,500),
            ('D18','orders','proposal',1,'2026-02-01','2027-01-01','D17',0),
            ('D19','orders','approved',1,'2026-03-01','2027-01-01','D17',300),
            ('D20','other','approved',1,'2026-03-01','2027-01-01',None,100),
            ('D21','orders','approved',0,'2026-03-01','2027-01-01','D19',100),
        ])
        def resolve(scope, business_day):
            rows = con.execute('SELECT id,supersedes,value FROM policy WHERE scope=? AND state=? AND authorized=1 AND start<=? AND end>?', (scope,'approved',business_day,business_day)).fetchall()
            # Fixture uses direct supersession only. A production graph needs cycle checks and transitive resolution.
            superseded = {r[1] for r in rows if r[1] is not None}
            remaining = [r for r in rows if r[0] not in superseded]
            if len(remaining) != 1:
                return 'BLOCK_CONFLICT_OR_MISSING'
            return remaining[0][0], remaining[0][2]
        old = resolve('orders','2026-02-01')
        new = resolve('orders','2026-04-01')
        assert old == ('D17',500) and new == ('D19',300)
        assert resolve('missing','2026-04-01') == 'BLOCK_CONFLICT_OR_MISSING'
        con.execute('INSERT INTO policy VALUES(?,?,?,?,?,?,?,?)',('D22','orders','approved',1,'2026-03-01','2027-01-01',None,200))
        conflict = resolve('orders','2026-04-01')
        assert conflict == 'BLOCK_CONFLICT_OR_MISSING'
        con.execute('CREATE TABLE records(id TEXT,tenant TEXT,allowed INTEGER,body TEXT)')
        con.executemany('INSERT INTO records VALUES(?,?,?,?)',[('R1','A',1,'applicable fixture'),('R2','A',0,'revoked fixture'),('R3','B',1,'other tenant')])
        def retrieve(tenant):
            return [r[0] for r in con.execute('SELECT id FROM records WHERE tenant=? AND allowed=1 ORDER BY id',(tenant,))]
        visible = retrieve('A'); assert visible == ['R1']
        con.execute('UPDATE records SET allowed=0 WHERE id=?',('R1',))
        after_revoke = retrieve('A'); assert after_revoke == []
        con.commit();con.close()
        artifact = root/'candidate.txt';artifact.write_text('approved candidate r1\n')
        manifest = {'revision':'r1','files':{'candidate.txt':sha(artifact)},'next':'verify'}
        packet = root/'handoff.json';packet.write_text(json.dumps(manifest,sort_keys=True))
        expected_packet = sha(packet) # trusted test fixture, not a signature
        evidence = {'revision':'r1','digest':sha(artifact),'passed':True}
        def verify(current_revision):
            if not packet.exists() or sha(packet) != expected_packet: return 'BLOCK_PACKET'
            m=json.loads(packet.read_text())
            for name,digest in m['files'].items():
                f=root/name
                if not f.exists() or sha(f)!=digest:return 'BLOCK_ARTIFACT'
            if current_revision!=m['revision'] or evidence['revision']!=current_revision or evidence['digest']!=sha(artifact) or not evidence['passed']:
                return 'BLOCK_EVIDENCE'
            return 'READY_TO_VERIFY' # not release approval
        intact=verify('r1');stale=verify('r2')
        assert intact=='READY_TO_VERIFY' and stale=='BLOCK_EVIDENCE'
        artifact.write_text('modified candidate\n');changed=verify('r1');assert changed=='BLOCK_ARTIFACT'
        artifact.unlink();missing=verify('r1');assert missing=='BLOCK_ARTIFACT'
        packet.write_text('{}');tampered=verify('r1');assert tampered=='BLOCK_PACKET'
    net=lambda n: Fraction(5,4)*n-8
    assert net(6)==Fraction(-1,2) and net(7)==Fraction(3,4)
    # Six optional passages of 1000 tokens each; four required of 1500 each.
    required=[1500]*4; optional=[1000]*6
    def select(items):
        left=8000; accepted=[]
        for kind,cost in items:
            if cost<=left:accepted.append((kind,cost));left-=cost
        return sum(cost for kind,cost in accepted if kind=='required'),left
    opt=[('optional',x) for x in optional]; req=[('required',x) for x in required]
    recent=select(opt+req);priority=select(req+opt)
    assert recent==(1500,500) and priority==(6000,0)
    return {'old_policy':old,'new_policy':new,'conflict':conflict,'visible':visible,'after_revoke':after_revoke,'intact':intact,'stale':stale,'changed':changed,'missing':missing,'tampered':tampered,'net_6':str(net(6)),'net_7':str(net(7)),'required_tokens_recency':recent[0],'required_tokens_priority':priority[0]}

LABS={'L65-02':lab65}
if __name__=='__main__':
    for key in sys.argv[1:] or LABS:
        print(key,LABS[key]())
