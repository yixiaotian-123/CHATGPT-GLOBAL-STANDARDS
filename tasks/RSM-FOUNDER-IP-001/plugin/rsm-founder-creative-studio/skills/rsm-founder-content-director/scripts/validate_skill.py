#!/usr/bin/env python3
"""Static package and regression-fixture validator. NOT a model-behavior evaluator."""
import json, pathlib, re, sys

root = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parents[1]
errors=[]
def req(p):
    f=root / p
    if not f.is_file() or f.stat().st_size == 0: errors.append(f"MISSING_OR_EMPTY: {p}")
    return f
files=["SKILL.md","references/brand-and-evidence.md","references/creative-engine.md","references/gates-and-evals.md","references/interop.md","assets/creative-brief.md","tests/scenarios.json","agents/openai.yaml"]
for f in files:req(f)
skill=(root/'SKILL.md').read_text(encoding='utf-8')
m=re.match(r'\A---\n(.*?)\n---\n', skill, re.S)
if not m: errors.append('INVALID_FRONTMATTER')
else:
    front=m.group(1)
    name=re.search(r'^name:\s*(.+)$',front,re.M)
    descr=re.search(r'^description:\s*(.+)$',front,re.M)
    if not name or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',name.group(1).strip()):errors.append('INVALID_NAME')
    elif name.group(1).strip()!=root.name:errors.append('FOLDER_NAME_MISMATCH')
    if not descr or not 1<=len(descr.group(1))<=1024:errors.append('INVALID_DESCRIPTION')
for phrase in ['RSM-FOUNDER-IP-001','GO/REWORK/HOLD/REJECT','一只杯子，不能只负责好看','当前','信任','购买','观众','授权']:
    if phrase not in skill:errors.append(f'MISSING_CORE_RULE: {phrase}')
for match in re.findall(r'`((?:references|assets|tests|scripts)/[^`]+)`',skill):
    if not (root/match).exists():errors.append(f'BROKEN_REFERENCE: {match}')
try:
    tests=json.loads((root/'tests/scenarios.json').read_text(encoding='utf-8'))
    if len(tests)<8:errors.append('INSUFFICIENT_REGRESSION_CASES')
    ids=[t['id'] for t in tests]
    if len(ids)!=len(set(ids)):errors.append('DUPLICATE_TEST_ID')
    for t in tests:
        if not all(k in t and t[k] for k in ('id','request','expected_decision','must_include')):errors.append('BAD_TEST_CASE '+str(t))
except Exception as e:errors.append('TEST_PARSE_FAILURE '+str(e))
if errors:
    print('STATIC_FAIL:', '\n - '.join(errors));sys.exit(1)
print(f'STATIC_PASS: {root.name}, {len(files)} required files, {len(tests)} regression fixtures, YAML metadata shape valid')
print('BEHAVIOR_NOT_TESTED: Run fixtures with skill enabled in Codex/ChatGPT and review actual outputs.')
