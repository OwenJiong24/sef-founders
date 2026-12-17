"""L46-02: isolated fixtures, real library AEAD and HMAC; no network or production data.
Requires Python 3.10+ and cryptography (see requirements.txt)."""
import sys, os, hmac, hashlib
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.exceptions import InvalidTag

def lab46():
    keys = {k: AESGCM.generate_key(bit_length=256) for k in ('K1','K2')}
    # Fresh random nonce per encryption; this small fixture is not a production nonce policy.
    def write(k, object_id, value):
        nonce = os.urandom(12)
        return k, nonce, AESGCM(keys[k]).encrypt(nonce, value, object_id.encode())
    def read(record, expected_id):
        k, nonce, ciphertext = record
        return AESGCM(keys[k]).decrypt(nonce, ciphertext, expected_id.encode())
    expected = {'order:A': b'fixture address A', 'order:B': b'fixture address B'}
    current = {i:write('K1', i, v) for i,v in expected.items()}
    backup = dict(current)
    assert all(read(current[i],i)==v for i,v in expected.items())
    def rejected(record, object_id):
        try: read(record,object_id)
        except InvalidTag: return True
        return False
    swapped = rejected(current['order:A'],'order:B')
    k,n,c = current['order:A']
    modified = rejected((k,n,c[:-1]+bytes([c[-1]^1])), 'order:A')
    assert swapped and modified
    for i, r in list(current.items()):
        current[i] = write('K2',i,read(r,i))
    assert all(read(current[i],i)==v for i,v in expected.items())
    assert all(read(backup[i],i)==v for i,v in expected.items())
    del keys['K1'] # deliberately remove read capability; not secure memory erasure
    unavailable = 0
    for i,r in backup.items():
        try: read(r,i)
        except KeyError: unavailable += 1
    assert unavailable == 2
    assert all(read(current[i],i)==v for i,v in expected.items())
    # Generic fixture, not a provider webhook protocol.
    secret=os.urandom(32); event=b'fixture-event:001'; tag=hmac.digest(secret,event,'sha256')
    checks=[hmac.compare_digest(tag,hmac.digest(secret,body,'sha256')) for body in (event,event,b'fixture-event:002')]
    seen=set(); effects=0
    for body, valid in zip((event,event,b'fixture-event:002'),checks):
        if valid and body not in seen: seen.add(body); effects+=1
    assert checks==[True,True,False] and effects==1
    return {'swapped_rejected':swapped,'modified_rejected':modified,'current_readable_after_retirement':2,'backup_unavailable_after_retirement':unavailable,'message_checks':checks,'modeled_effects':effects}
LABS={'L46-02':lab46}
if __name__=='__main__':
    for k,f in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k: print(k,f())
