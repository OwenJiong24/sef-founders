"""L48-02: synthetic data dispositions and recovery, not legal or production validation."""
from contextlib import closing
import sqlite3, tempfile, sys, json
from pathlib import Path

def lab48():
    with tempfile.TemporaryDirectory() as folder:
        root=Path(folder)
        with closing(sqlite3.connect(root/'live.db')) as live, live, closing(sqlite3.connect(root/'old.db')) as backup, backup, closing(sqlite3.connect(root/'decisions.db')) as decisions, decisions:
            live.executescript('''CREATE TABLE profile(subject TEXT PRIMARY KEY, address TEXT);
                CREATE TABLE marketing(subject TEXT PRIMARY KEY, preference TEXT);
                CREATE TABLE search_copy(subject TEXT PRIMARY KEY, snippet TEXT);
                CREATE TABLE ledger(subject TEXT PRIMARY KEY, amount INTEGER, purpose TEXT);
                CREATE TABLE applied(request TEXT PRIMARY KEY);''')
            for user,address,amount in [('U1','fictional address A',6000),('U2','fictional address B',4000)]:
                live.execute('INSERT INTO profile VALUES (?,?)',(user,address))
                live.execute('INSERT INTO marketing VALUES (?,?)',(user,'fictional preference'))
                live.execute('INSERT INTO search_copy VALUES (?,?)',(user,address))
                live.execute('INSERT INTO ledger VALUES (?,?,?)',(user,amount,'ordinary'))
            live.commit();live.backup(backup)
            decisions.executescript('''CREATE TABLE disposition(request TEXT PRIMARY KEY, subject TEXT, supplier_confirmed INTEGER);
                INSERT INTO disposition VALUES ('R1','U1',0);''')
            def apply(conn):
                with conn:
                    for req,subject,_ in decisions.execute('SELECT * FROM disposition ORDER BY request'):
                        if conn.execute('SELECT 1 FROM applied WHERE request=?',(req,)).fetchone():continue
                        for table in ('profile','marketing','search_copy'):
                            conn.execute(f'DELETE FROM {table} WHERE subject=?',(subject,))
                        conn.execute("UPDATE ledger SET purpose='restricted_accounting' WHERE subject=?",(subject,))
                        conn.execute('INSERT INTO applied VALUES (?)',(req,))
            def observe(conn):
                return [conn.execute(f'SELECT COUNT(*) FROM {t} WHERE subject=?',('U1',)).fetchone()[0] for t in ('profile','marketing','search_copy')]
            def gate(conn):
                return observe(conn)==[0,0,0] and conn.execute("SELECT amount,purpose FROM ledger WHERE subject='U1'").fetchone()==(6000,'restricted_accounting') and bool(decisions.execute("SELECT supplier_confirmed FROM disposition WHERE request='R1'").fetchone()[0])
            apply(live);after=observe(live);assert after==[0,0,0]
            before_confirmation=gate(live);assert not before_confirmation
            with closing(sqlite3.connect(root/'restored.db')) as restored, restored:
                backup.backup(restored)
                resurrected=observe(restored);assert resurrected==[1,1,1]
                apply(restored);replayed=observe(restored);assert replayed==[0,0,0]
                before='\n'.join(restored.iterdump());apply(restored);assert before=='\n'.join(restored.iterdump())
                other=[restored.execute(f'SELECT COUNT(*) FROM {t} WHERE subject=?',('U2',)).fetchone()[0] for t in ('profile','marketing','search_copy')];assert other==[1,1,1]
                ledger=restored.execute('SELECT subject,amount,purpose FROM ledger ORDER BY subject').fetchall();assert ledger==[('U1',6000,'restricted_accounting'),('U2',4000,'ordinary')]
                assert not gate(restored)
                with decisions:decisions.execute("UPDATE disposition SET supplier_confirmed=1 WHERE request='R1'")
                completed=gate(restored);assert completed
            return {'after_deletion':after,'old_snapshot_resurrected':resurrected,'after_replay':replayed,'other_subject_copies':other,'ledger':ledger,'replay_idempotent':True,'before_confirmation':before_confirmation,'after_confirmation':completed}
LABS={'L48-02':lab48}
if __name__=='__main__':
    for key in ([sys.argv[1]] if len(sys.argv)>1 else LABS):print(key,'PASS',json.dumps(LABS[key](),ensure_ascii=False))
