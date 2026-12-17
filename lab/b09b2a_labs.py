"""L47-02: harmless offline files, actual Ed25519 signatures, synthetic inventory and advisory."""
import hashlib,json,sys,tempfile
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature

def lab47():
    key=Ed25519PrivateKey.generate(); public=key.public_key()
    other=Ed25519PrivateKey.generate()
    digest=lambda b:hashlib.sha256(b).hexdigest()
    with tempfile.TemporaryDirectory() as tmp:
        a=Path(tmp)/'release-a.txt'; b=Path(tmp)/'release-b.txt'
        a.write_bytes(b'harmless fixture release A'); b.write_bytes(b'harmless fixture release B')
        graph={'app':['image-A','cache-B'],'image-A':['parser-C@1.4'],'cache-B':['component-D'],'parser-C@1.4':[],'component-D':[]}
        def signed(path,source,signer=key):
            statement=json.dumps({'builder':'teaching-builder','source':source,'subject_sha256':digest(path.read_bytes()),'inventory':graph},sort_keys=True,separators=(',',':')).encode()
            return statement,signer.sign(statement)
        def check(path,statement,signature):
            try: public.verify(signature,statement); valid=True
            except InvalidSignature: valid=False
            s=json.loads(statement)
            bound=s['subject_sha256']==digest(path.read_bytes())
            allowed=s['source']=='approved-commit' and s['builder']=='teaching-builder'
            inventory=s['inventory']==graph
            return (valid,bound,allowed,inventory,valid and bound and allowed and inventory)
        sa, siga=signed(a,'approved-commit'); sb,sigb=signed(b,'other-commit'); so,sigo=signed(a,'approved-commit',other)
        approved=check(a,sa,siga); disallowed=check(b,sb,sigb); unknown=check(a,so,sigo)
        a.write_bytes(a.read_bytes()+b' changed')
        modified=check(a,sa,siga)
        assert approved==(True,True,True,True,True)
        assert disallowed==(True,True,False,True,False)
        assert unknown==(False,True,True,True,False)
        assert modified==(True,False,True,True,False)
        direct=set(graph['app']); seen=set(); queue=list(direct)
        while queue:
            item=queue.pop()
            if item in seen: continue
            seen.add(item);queue.extend(graph[item])
        advisory={'parser-C@1.4'}
        direct_matches=sorted(direct&advisory); full_matches=sorted(seen&advisory)
        assert direct_matches==[] and full_matches==['parser-C@1.4']
        return {'approved':approved,'disallowed_input':disallowed,'unknown_key':unknown,'modified_artifact':modified,'direct_matches':direct_matches,'graph_matches':full_matches}
LABS={'L47-02':lab47}
if __name__=='__main__':
    for k,f in LABS.items():
        if len(sys.argv)==1 or sys.argv[1]==k: print(k,f())
