"""Static release checks; not behavioral tests."""
from pathlib import Path
import re
import yaml
ROOT = Path(__file__).resolve().parents[1]
required = """SKILL.md README.md README.en.md LICENSE CHANGELOG.md CONTRIBUTING.md SECURITY.md .gitignore references/setup.md references/knowledge.md references/continuity.md references/routing.md references/governance.md adapters/chatgpt.md adapters/google-drive.md adapters/dot.md templates/knowledge-index.md templates/global-instructions.md templates/project-instructions.md templates/task-state.md templates/active-knowledge.md templates/user-config.yaml templates/audit-report.md tests/acceptance.md tests/fixtures/knowledge-index.md tests/fixtures/project-a.md tests/fixtures/project-b.md tests/fixtures/task-state.md tests/fixtures/untrusted.md .github/ISSUE_TEMPLATE/feature_request.md .github/ISSUE_TEMPLATE/bug_report.md .github/pull_request_template.md .github/workflows/validate.yml scripts/validate.py""".split()
errors = [f"Missing: {f}" for f in required if not (ROOT/f).is_file()]
try:
    skill = (ROOT/'SKILL.md').read_text(encoding='utf-8')
    assert skill.startswith('---\n')
    meta = yaml.safe_load(skill.split('---', 2)[1])
    name = meta['name']
    assert name == 'ai-knowledge-hub' and re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) and len(name)<=64
    assert isinstance(meta['description'], str) and 0<len(meta['description'])<=1024
    for ref in re.findall(r'(?:references|adapters|templates|tests)/[\w./-]+', skill):
        if not (ROOT/ref).exists(): errors.append(f'Missing skill reference: {ref}')
    yaml.safe_load((ROOT/'templates/user-config.yaml').read_text(encoding='utf-8'))
except Exception as exc:
    errors.append(f'Metadata/config invalid: {exc!r}')
for file in ROOT.rglob('*.md'):
    if '.git' in file.parts: continue
    for target in re.findall(r'\[[^\]\n]+\]\(([^)\s]+)\)', file.read_text(encoding='utf-8')):
        if target.startswith(('https://','http://','mailto:','#')): continue
        path = target.split('#',1)[0]
        if path and not (file.parent/path).exists(): errors.append(f'{file.relative_to(ROOT)}: broken link {target}')
if errors:
    raise SystemExit('FAIL\n'+'\n'.join(errors))
print(f'PASS: {len(required)} required files, Skill metadata, config YAML and local Markdown links')
