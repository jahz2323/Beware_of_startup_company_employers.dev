"""Verify all package payloads and reconstructed original archive byte streams."""
import hashlib,json
from pathlib import Path
from legacy.restore import load_recipes,verify_recipe,hashfile
ROOT=Path(__file__).resolve().parent
m=json.loads((ROOT/'MANIFEST.json').read_text())
for item in m['files']:
    p=ROOT/item['path']
    if not p.is_file() or p.stat().st_size!=item['bytes'] or hashfile(p)!=item['sha256']:
        raise ValueError(f"Package payload mismatch: {item['path']}")
recipes=load_recipes()
if len(recipes)!=m['archive_count']:raise ValueError('archive count mismatch')
for r in recipes:verify_recipe(r)
contract=ROOT/'animal_resolution_plan_2026_12_10/animal_validation_contract_v2.json'
if hashfile(contract)!=m['original_contract_sha256']:raise ValueError('validation contract changed')
print(f"Verified {len(m['files'])} package payloads and reconstructed all {len(recipes)} original archive SHA256 byte streams; no scientific replay implied.")
