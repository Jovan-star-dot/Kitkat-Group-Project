#!/usr/bin/env python3
"""Lab 11 artifact checks. Does not invoke a model; verifies saved outputs only."""
from pathlib import Path
import json, subprocess, sys, hashlib
from jsonschema import Draft202012Validator
HERE=Path(__file__).resolve().parent; SC=HERE.parents[1]/'MASY1800_ET_Agent_Scaffold_v1_0'
ORDER=['landscape_agent','creation_agent','innovation_classification_agent','promethean_classification_agent','diffusion_agent','organizational_adoption_agent','adoption_agent']
CASES=['case_a_customer_service_ai','case_b_humanoid_robotics','case_c_quantum_computing','case_a_contrast','case_b_contrast','case_c_contrast']
out_v=Draft202012Validator(json.loads((SC/'core/output_schema.json').read_text()))
in_v=Draft202012Validator(json.loads((SC/'core/input_schema.json').read_text()))
fails=0; manifest=[]
def rep(ok,msg):
    global fails; fails+=not ok; print(('PASS: ' if ok else 'FAIL: ')+msg)
r=subprocess.run([sys.executable,'tools/check_frozen_core.py'],cwd=SC,capture_output=True,text=True); print(r.stdout.strip()); rep(r.returncode==0,'frozen core')
for c in CASES:
    rep(not list(in_v.iter_errors(json.loads((HERE/'cases'/f'{c}.json').read_text()))),f'{c} input schema')
    for a in ORDER:
        p=HERE/'responses'/c/f'{a}.json'; d=json.loads(p.read_text())
        errs=list(out_v.iter_errors(d)); rep(not errs,f'{c}/{a} full JSON Schema')
        s=subprocess.run([sys.executable,str(SC/'tools/validate_response.py'),str(p)],capture_output=True,text=True)
        rep(s.returncode==0,f'{c}/{a} scaffold validator')
        meta=json.loads((SC/'agents'/a/'agent_metadata.json').read_text())
        exp_v='1.0-team-l11-scope1' if a=='adoption_agent' else meta['version']
        rep(d['agent']['name']==meta['name'] and d['agent']['version']==exp_v,f'{c}/{a} identity {d["agent"]["name"]} {d["agent"]["version"]}')
        manifest.append({'case':c,'agent':a,'response':str(p.relative_to(HERE)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'packet_sha256':hashlib.sha256((HERE/'packets'/c/f'{a}.txt').read_bytes()).hexdigest()})
bad=HERE/'logs/malformed_probe.json'; bad.write_text('{"agent": {"name": "x"}, "evidence": "not-an-array"')
s=subprocess.run([sys.executable,str(SC/'tools/validate_response.py'),str(bad)],capture_output=True,text=True)
rep(s.returncode!=0,'malformed JSON probe rejected (nonzero exit): '+s.stdout.strip()[:60])
(HERE/'artifact_manifest.json').write_text(json.dumps(manifest,indent=2))
print(f'{len(manifest)} responses; failures={fails}'); sys.exit(1 if fails else 0)
