"""Validate local documentation links and regenerate the consolidated specification."""
from pathlib import Path
import re

root = Path(__file__).resolve().parent.parent
folder = root / 'docs' / 'projeto'
sources = sorted(folder.glob('[0-9][0-9]-*.md'))
if len(sources) != 7:
    raise SystemExit('Expected seven numbered source documents.')
parts = ['# Castilho Gestão Escolar — Especificação do projeto\n\n'
         'Versão documental 0.2 · Documento de planejamento.\n\n'
         'Gerado a partir dos sete documentos fonte em `docs/projeto/`. '
         'Não editar este arquivo manualmente. '
         'As funcionalidades propostas não são declaradas como implementadas.\n\n'
         '[Índice e manutenção](README.md) · '
         '[Especificação-base](../specs/gestao-academica.md)\n\n'
         'Este pacote registra requisitos, dados, fluxos, arquitetura, etapas e aceitação. '
         'O proprietário continua como único usuário autorizado; acesso real por profissional é uma etapa futura.\n']
for path in sources:
    content = path.read_text(encoding='utf-8').strip()
    if not content.startswith('# '):
        raise SystemExit(f'Missing title: {path.name}')
    if 'TODO' in content or 'Lorem ipsum' in content:
        raise SystemExit(f'Unresolved placeholder: {path.name}')
    # Demote headings one level within the consolidated file.
    content = re.sub(r'^(#{1,5}) ', r'#\1 ', content, flags=re.M)
    parts.append('\n---\n\n' + content + '\n')
output = folder / 'ESPECIFICACAO_COMPLETA.md'
output.write_text('\n'.join(parts), encoding='utf-8')
errors = []
for path in [folder / 'README.md', *sources, output, root / 'docs/specs/gestao-academica.md']:
    for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
        target = target.split('#')[0]
        if not target or re.match(r'[a-zA-Z][a-zA-Z0-9+.-]*:', target):
            continue
        if not (path.parent / target).resolve().exists():
            errors.append(f'{path.name}: broken local link {target}')
if errors:
    raise SystemExit('\n'.join(errors))
print(f'Validated seven source documents and local links; generated {output.relative_to(root)} ({len(output.read_text().split())} words).')
