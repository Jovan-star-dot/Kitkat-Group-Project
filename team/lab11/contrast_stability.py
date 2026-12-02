#!/usr/bin/env python3
"""Compare base vs contrast outputs: general_et_finding text similarity (difflib) and
application/organization similarity. Lexical measure only; not a semantic judgment."""
import json, difflib
from pathlib import Path
R=Path(__file__).resolve().parent/'responses'
ORDER=['landscape_agent','creation_agent','innovation_classification_agent','promethean_classification_agent','diffusion_agent','organizational_adoption_agent','adoption_agent']
PAIRS=[('case_a_customer_service_ai','case_a_contrast'),('case_b_humanoid_robotics','case_b_contrast'),('case_c_quantum_computing','case_c_contrast')]
sim=lambda a,b: difflib.SequenceMatcher(None,a,b).ratio()
print('pair | agent | general_et sim | org_specific sim')
for b,c in PAIRS:
    for a in ORDER:
        x=json.loads((R/b/f'{a}.json').read_text()); y=json.loads((R/c/f'{a}.json').read_text())
        print(f"{c} | {a} | {sim(x['general_et_finding'],y['general_et_finding']):.2f} | {sim(x['organization_specific_finding'],y['organization_specific_finding']):.2f}")
