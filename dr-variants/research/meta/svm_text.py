"""Takes the hand-written text of the DR Meta Comparison page into mkpage_svm.py.

The page's text is edited on the page itself; mkpage_svm.py holds a copy (its strings TOP, MISSES, BOUNDS) and writes it
out again with the tables.  After an edit of the page, run this on it, then rebuild and compare:

    python svm_text.py ../../../skeleton-variant-meta/report/WRITEUP.md
    python mkpage_svm.py ../../../skeleton-variant-meta/report/WRITEUP.md
    git diff --stat ../../../skeleton-variant-meta/report/WRITEUP.md

No difference: every edit was text, and the script now has it.  A difference is an edit inside something the script
writes (a table, its header, a per-case heading): make that one in mkpage_svm.py by hand.

The three pieces of text: from the top down to the first "### 2qt DRs" (the rows of the within-goal table are left to
the script); "## Reasons for missing a within-goal solution" down to its table; "## Other lower-bound rules" down to its first
"#### 2qt DRs" (the three factors of its paragraph are left to the script).

usage: svm_text.py PAGE.md"""
import sys, os, re

GEN = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'mkpage_svm.py')
DOC = 'https://docs.google.com/document/d/13F8HonrKJyHjU9EwfiHDRyY4X77vPriYeaVSrh5guq0'
FACTORS = ((r'by a factor of [0-9.\-]+x over the baseline', 'by a factor of {SIMPLE}x over the baseline'),
           (r'by [0-9.\-]+x over simple', 'by {CCA}x over simple'),
           (r'by [0-9.\-]+x over corner-case-aware', 'by {COMP}x over corner-case-aware'))


def main(page):
    L = open(page).read().split('\n')
    def at(line, start=0):
        hits = [i for i in range(start, len(L)) if L[i] == line]
        assert hits, f'not on the page: {line!r}'
        return hits[0]
    def block(lines):
        s = '\n'.join(lines)
        assert "'''" not in s and '\\' not in s and '{' not in s and '}' not in s, 'a character the copy cannot hold'
        return s.replace(DOC, '{DOC}').replace('(app/)', '({APP})')

    # the top, with the rows of the within-goal table taken out
    top = L[:at('### 2qt DRs (goal 12)')]
    h = top.index('| Corner case | Within-goal DRs | DRs in the sample |')
    end = next(i for i in range(h + 2, len(top)) if not top[i].startswith('|'))
    top[h + 2:end] = ['<ROWS>']
    top = block(top).replace('<ROWS>', '{PRIOR_ROWS}')
    # the misses: down to the table
    a = at('## Reasons for missing a within-goal solution')
    misses = block(L[a:next(i for i in range(a, len(L)) if L[i].startswith('| Corner case |'))])
    # the bounds: down to the first per-qt heading, with the three factors taken out
    a = at('## Other lower-bound rules')
    bounds = block(L[a:at('#### 2qt DRs (goal 12)', a)])
    for pat, new in FACTORS:
        bounds, n = re.subn(pat, new, bounds)
        assert n == 1, f'the paragraph on the bounds no longer has: {pat}'

    src = open(GEN).read()
    for name, text in (('TOP', top), ('MISSES', misses), ('BOUNDS', bounds)):
        assert text.endswith('\n'), f'{name}: a blank line before what the script writes'
        src, n = re.subn(rf"(?s)^{name} = r'''.*?'''$", lambda _: f"{name} = r'''{text}'''", src, count=1, flags=re.M)
        assert n == 1, name
    open(GEN, 'w').write(src)
    print('taken into mkpage_svm.py:', ', '.join(f'{name} {text.count(chr(10))} lines' for name, text in (('TOP', top), ('MISSES', misses), ('BOUNDS', bounds))))


if __name__ == '__main__':
    main(sys.argv[1])
