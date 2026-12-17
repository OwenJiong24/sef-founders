"""Deterministic teaching model: synthetic milliseconds, no external services."""
import math,statistics,sys

def percentile(x,p):
    return sorted(x)[math.ceil(len(x)*p)-1]

def queue(arrivals, service):
    end=0; rows=[]
    for a,s in zip(arrivals,service):
        start=max(a,end);end=start+s;rows.append((a,start,end))
    return rows

def lab49():
    service=[10]*10
    normal=queue([i*20 for i in range(10)],service)
    burst=queue([i*5 for i in range(10)],service)
    closed=queue([i*10 for i in range(10)],service)
    def stats(rows):
        times=[e-a for a,s,e in rows]
        return {'p95_ms':percentile(times,.95),'max_wait_ms':max(s-a for a,s,e in rows),'within_25_ms':sum(t<=25 for t in times)}
    assert stats(normal)=={'p95_ms':10,'max_wait_ms':0,'within_25_ms':10}
    assert stats(burst)=={'p95_ms':55,'max_wait_ms':45,'within_25_ms':4}
    assert stats(closed)==stats(normal)
    a=[100]*95+[4000]*5;b=[295]*100
    assert statistics.mean(a)==statistics.mean(b)==295
    assert percentile(a,.99)==4000 and percentile(b,.99)==295
    return {'open_normal':stats(normal),'open_burst':stats(burst),'closed_one_client':stats(closed),'equal_mean_ms':295,'p99_ms':[4000,295]}
LABS={'L49-02':lab49}
if __name__=='__main__':
    for k,fn in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k: print(k,fn())
