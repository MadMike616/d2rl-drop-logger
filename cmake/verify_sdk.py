"""Verify redistributed official SDK inputs. MIT, MadMike."""
from pathlib import Path
import hashlib,json,sys
root=Path(sys.argv[1]);pin=json.loads((root/'PIN.json').read_text())
assert pin['sdk_version']=='0.5.0' and pin['abi']==5
assert pin['revision']=='8d6bf3633554800f0f870d9ae84fc1935ce223a3'
for name,digest in pin['files'].items():
    assert hashlib.sha256((root/name).read_bytes()).hexdigest()==digest,'SDK pin mismatch: '+name
