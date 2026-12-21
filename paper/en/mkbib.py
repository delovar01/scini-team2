import re
tex = open('main.tex', encoding='utf-8').read()
cite_re = re.compile(re.escape(chr(92) + 'cite{') + r'([^}]*)\}')
keys = {k.strip() for g in cite_re.findall(tex) for k in g.split(',')}
bib = open('../../sources/references.bib', encoding='utf-8').read()
out = []
for e in re.split(r'\n(?=@)', bib):
    m = re.match(r'@\w+\{([^,]+),', e.strip())
    if m and m.group(1) in keys:
        # русские служебные пометки в note не нужны английскому списку
        e = '\n'.join(l for l in e.strip().splitlines()
                      if not (l.strip().startswith('note') and re.search('[А-яЁё]', l)))
        # IEEEtran переводит заголовки в строчные: аббревиатуры (LLM, AI, RAG) берём в скобки
        def keep_caps(m):
            body = re.sub(r'(?<![{\w])([A-Z][A-Za-z]*[A-Z][A-Za-z0-9-]*)', r'{\1}', m.group(2))
            return m.group(1) + body + '}'
        e = re.sub(r'(\btitle\s*=\s*\{)(.*)\}', keep_caps, e)
        out.append(e)
found = {re.match(r'@\w+\{([^,]+),', e).group(1) for e in out}
print('missing', keys - found)
for e in out:
    if re.search('[А-яЁё]', e):
        print('CYR', e[:200])
open('refs.bib', 'w', encoding='utf-8').write('\n\n'.join(out) + '\n')
