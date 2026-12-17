"""L54-02: deterministic economics, no network or persistent state."""
import sys

def lab54():
    def balance(q):
        return 200*q - (2_000_000 if q <= 12_000 else 2_600_000)
    balances = {q: balance(q) for q in [5_000,10_000,12_000,12_001,13_000]}
    assert list(balances.values()) == [-1_000_000,0,400_000,-199_800,0]
    def queue(seats):
        pending=accepted=generated=0
        for _ in range(6):
            incoming=seats*6
            generated+=incoming
            pending+=incoming
            finished=min(pending,12)
            pending-=finished
            accepted+=finished
            assert generated==accepted+pending
        return {'generated':generated,'accepted':accepted,'pending':pending}
    two,three=queue(2),queue(3)
    assert two=={'generated':72,'accepted':72,'pending':0}
    assert three=={'generated':108,'accepted':72,'pending':36}
    def tco(initial,monthly,exit_cost,months):
        return initial+monthly*months+exit_cost
    costs={m:(tco(8000,900,2000,m),tco(2000,1500,4000,m)) for m in (3,12)}
    assert costs=={3:(12700,10500),12:(20800,24000)}
    return {'balance_cents':balances,'two_seats':two,'three_seats':three,'tco_dollars_A_B':costs}
LABS={'L54-02':lab54}
if __name__=='__main__':
    for k in sys.argv[1:] or LABS:
        print(k,LABS[k]())
