"""L28-01: localizing a provider's field-name change; no network or files."""
old={'amount_cents':4000};new={'minor_units':4000}
def direct_order(p):return p['amount_cents']
def direct_settlement(p):return p['amount_cents']
def old_adapter(p):return p['amount_cents']
def new_adapter(p):return p['minor_units']
def order(amount):return amount
def settlement(amount):return amount
assert direct_order(old)==direct_settlement(old)==4000
failures=0
for caller in (direct_order,direct_settlement):
    try:caller(new)
    except KeyError:failures+=1
print('Direct callers failing after field-name change:',failures);assert failures==2
for adapter,p in ((old_adapter,old),(new_adapter,new)):
    assert order(adapter(p))==settlement(adapter(p))==4000
print('Both unchanged callers pass using updated adapter')
print('PASS: this structural change is localized; semantic changes are not tested')
