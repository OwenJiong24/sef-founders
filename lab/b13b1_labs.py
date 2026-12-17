"""Deterministic scheduling and real local Git composition, no production services."""
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess,sys

def critical(tasks):
    finish={}; active=set()
    def visit(k):
        if k in finish:return finish[k]
        if k in active:raise ValueError('cycle')
        active.add(k);duration,parents=tasks[k]
        finish[k]=duration+max((visit(x) for x in parents),default=0)
        active.remove(k);return finish[k]
    for k in tasks:visit(k)
    return finish

def lab66():
    times=critical({'A':(2,()),'B':(3,('A',)),'C':(2,('A',)),'D':(1,('B','C'))})
    assert times=={'A':2,'B':5,'C':4,'D':6}
    try:critical({'A':(1,('B',)),'B':(1,('A',))})
    except ValueError:cycle_rejected=True
    else:raise AssertionError('cycle accepted')
    backlog={n:4*max(0,n-12) for n in (12,18,24)}
    assert backlog=={12:0,18:24,24:48}
    with TemporaryDirectory(prefix='sef66-') as d:
        root=Path(d); repo=root/'repo';repo.mkdir()
        def git(path,*args):
            return subprocess.run(['git','-C',str(path),*args],check=True,capture_output=True,text=True,timeout=15).stdout.strip()
        git(repo,'init','-b','main');git(repo,'config','user.name','SEF lab');git(repo,'config','user.email','lab@example.invalid')
        git(repo,'config','commit.gpgsign','false');git(repo,'config','core.hooksPath',str(root/'no-hooks'))
        (repo/'discount.txt').write_text('300\n');(repo/'shipping.txt').write_text('200\n');git(repo,'add','.');git(repo,'commit','-m','baseline')
        baseline=git(repo,'rev-parse','HEAD'); a=root/'a';b=root/'b'
        git(repo,'worktree','add','-b','seat-a',str(a),baseline);git(repo,'worktree','add','-b','seat-b',str(b),baseline)
        def verify(path):
            # Test the committed snapshot, not a mutable checkout bearing the same HEAD.
            # This local sequential fixture rejects dirty inputs; real CI must isolate the checkout.
            revision=git(path,'rev-parse','HEAD')
            clean=not git(path,'status','--porcelain','--untracked-files=all')
            total=sum(int(git(path,'show',f'{revision}:{f}')) for f in ('discount.txt','shipping.txt'))
            return {'commit':revision,'total':total,'clean':clean,'passes':clean and total<=800}
        def commit(path,name,value):
            (path/name).write_text(str(value)+'\n');git(path,'add',name);git(path,'commit','-m',f'change {name}')
        def gate(candidate,evidence):return candidate['clean'] and candidate['passes'] and evidence['clean'] and evidence['passes'] and candidate['commit']==evidence['commit']
        start=verify(repo);commit(a,'discount.txt',500);commit(b,'shipping.txt',400)
        va,vb=verify(a),verify(b);assert start['total']==500 and va['total']==vb['total']==700 and va['passes'] and vb['passes']
        git(repo,'merge','--no-ff','-m','combine A','seat-a');git(repo,'merge','--no-ff','-m','combine B','seat-b')
        bad=verify(repo);assert not git(repo,'status','--porcelain') and bad['total']==900 and not bad['passes']
        assert not gate(bad,va) and not gate(bad,vb) and not gate(bad,bad)
        # An uncommitted fix must not approve the failing committed combination.
        (repo/'shipping.txt').write_text('300\n')
        dirty=verify(repo)
        assert dirty['commit']==bad['commit'] and dirty['total']==900 and not dirty['clean']
        assert not gate(dirty,dirty)
        git(repo,'restore','shipping.txt')
        assert verify(repo)==bad
        # Rebuild on the same immutable original target; never rewrite a real shared main.
        git(repo,'checkout','-b','candidate-fixed',baseline);commit(b,'shipping.txt',300)
        git(repo,'merge','--no-ff','-m','combine A','seat-a');git(repo,'merge','--no-ff','-m','combine revised B','seat-b')
        good=verify(repo);assert good['total']==800 and good['passes'] and good['commit']!=bad['commit']
        assert not gate(good,bad) and gate(good,good)
        # A dirty checkout with a previously verified HEAD cannot reuse the clean proof.
        (repo/'shipping.txt').write_text('400\n')
        dirty_good=verify(repo)
        assert dirty_good['commit']==good['commit'] and not dirty_good['clean'] and not gate(dirty_good,good)
        git(repo,'restore','shipping.txt')
        assert verify(repo)==good
        # A successful old branch proof is not valid evidence for a new combination.
        assert not gate(good,va)
        result={'earliest_finish':times,'cycle_rejected':cycle_rejected,'serial_hours':8,'parallel_hours':6,'backlog_after_four_weeks':backlog,'baseline':start['total'],'A':va['total'],'B':vb['total'],'clean_text_merge':True,'combined':bad['total'],'combined_pass':bad['passes'],'revised_combination':good['total'],'revised_pass':good['passes'],'stale_evidence_rejected':True,'independent_branch_evidence_rejected':True}
    return result
LABS={'L66-02':lab66}
if __name__=='__main__':
    for k in ([sys.argv[1]] if len(sys.argv)>1 else LABS):print(k,LABS[k]())
