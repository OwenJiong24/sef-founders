"""Local, isolated flow and actual Git integration experiments."""
import os, sys, subprocess, tempfile
from pathlib import Path

def l35():
    def sim(limit=None,rework=0):
        waiting=backlog=finished=0; records=[]
        for day in range(1,6):
            backlog+=20
            admitted=min(backlog, max(0,limit-waiting)) if limit is not None else backlog
            backlog-=admitted; waiting+=admitted
            reviewed=min(5,waiting); returned=min(rework,reviewed)
            done=reviewed-returned;waiting-=done;finished+=done
            assert waiting+backlog+finished==day*20
            records.append((day,admitted,done,waiting,backlog))
        return {'finished':finished,'started_waiting':waiting,'unstarted':backlog,'daily':records}
    a,b,c=sim(),sim(10),sim(10,1)
    assert (a['finished'],a['started_waiting'],a['unstarted'])==(25,75,0)
    assert (b['finished'],b['started_waiting'],b['unstarted'])==(25,5,70)
    assert (c['finished'],c['started_waiting'],c['unstarted'])==(20,6,74)
    return {'unlimited':a,'limited':b,'rework':c}

def l36():
    with tempfile.TemporaryDirectory(prefix='sef-git-') as tmp:
        root=Path(tmp); repo=root/'repo';repo.mkdir(); hooks=root/'empty-hooks';hooks.mkdir()
        env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
        env.update(GIT_CONFIG_NOSYSTEM='1',GIT_CONFIG_GLOBAL=os.devnull,GIT_TERMINAL_PROMPT='0')
        def g(*args,check=True):
            return subprocess.run(['git',*args],cwd=repo,env=env,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=check,timeout=10)
        def commit(msg):
            g('add','.');g('commit','-m',msg);return g('rev-parse','HEAD').stdout.strip()
        def write(name,content):(repo/name).write_text(content,encoding='utf-8')
        def total():
            return int(subprocess.check_output([sys.executable,'-B','order.py'],cwd=repo,env=env,text=True,timeout=10).strip())
        g('init','-b','main');g('config','user.name','SEF Teaching');g('config','user.email','teaching@example.invalid');g('config','commit.gpgsign','false');g('config','core.hooksPath',str(hooks))
        write('discount.py','DISCOUNT = 0\n')
        write('shipping.py','def fee(gross, net):\n    return 0 if net >= 5000 else 500\n')
        write('order.py','from discount import DISCOUNT\nfrom shipping import fee\ngross=5500\nnet=gross-DISCOUNT\nprint(net+fee(gross,net))\n')
        base=commit('Base policy');assert total()==5500
        g('checkout','-b','discount');write('discount.py','DISCOUNT = 1000\n');a=commit('Add discount');assert total()==5000
        g('checkout','-b','shipping',base);write('shipping.py','def fee(gross, net):\n    return 0 if gross >= 5000 else 500\n');b=commit('Change threshold basis');assert total()==5500
        g('checkout','main');g('merge','--ff-only','discount');g('merge','--no-ff','-m','Integrate shipping','shipping');merged=g('rev-parse','HEAD').stdout.strip()
        assert len(g('rev-list','--parents','-n','1',merged).stdout.split())==3
        assert all(g('merge-base','--is-ancestor',ref,merged,check=False).returncode==0 for ref in (base,a,b))
        bad=total();assert bad==4500 and bad!=5000
        write('shipping.py','def fee(gross, net):\n    return 0 if net >= 5000 else 500\n');fixed=commit('Restore agreed net threshold');assert total()==5000
        assert g('status','--porcelain').stdout==''
        # Keep output reproducible except for the executable's version. IDs are checked, not emitted.
        return {'git':g('--version').stdout.strip(),'branch_totals_cents':[5000,5500],'merge_parents':2,'both_ancestors':True,'merge_total_cents':bad,'expected_cents':5000,'fixed_total_cents':5000,'distinct_commit_ids':len({base,a,b,merged,fixed})==5,'clean_worktree':True}
LABS={'L35-02':l35,'L36-02':l36}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS:print(k,LABS[k]())
