"""Inject probes into v0.60 fixture source; execute in memory, no original writes."""
import sys,zipfile,sqlite3
from pathlib import Path
with zipfile.ZipFile(sys.argv[1]) as z:
    def get(name):return z.read('SE_Founders/lab/'+name).decode()
    src=get('b10b1_labs.py').replace("good=reconcile({'B':(6000,'KIT-B')});assert good", "assert reconcile({'B':(6000,'KIT-A')}) is True; return 'wrong SKU accepted'")
    ns={'__name__':'probe'};exec(compile(src,'baseline-L52','exec'),ns);print('BASELINE L52',ns['lab52']())
    src=get('b14a3_labs.py').replace("added=[repair(),repair()]", "with restored:restored.execute('INSERT INTO payments VALUES (?,?,?,?,?)',('COLLISION','O051',1000,'USD','captured'))\n        added=[repair(),repair()]")
    ns={'__name__':'probe'};exec(compile(src,'baseline-L72','exec'),ns)
    try:ns['lab72']()
    except sqlite3.IntegrityError as e: print('BASELINE L72 collision raised',e)
    else:raise AssertionError('expected uniqueness collision')
