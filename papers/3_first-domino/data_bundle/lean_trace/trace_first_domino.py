r"""Trace the first domino in two public Lean releases (First Domino v2, section 6).

Usage (Python 3, standard library only; run with -I):
    python -I trace_first_domino.py <alpoge_project_zeros_src> <gln_repo_root>

<alpoge_project_zeros_src>: Arithmetic/project-zeros/src from the 12 Dec 2026 archives
    (github.com/AndrewVSutherland/alpoge-anon-claude, original/Arithmetic_part*of14.tar.gz,
    SHA-256 as in original/tarballs.sha256).
<gln_repo_root>: a checkout of github.com/constantterm/gln at 9924a353b78b2920c20fdf585ae0e302d6206451.

It reads text only. It does not build or run Lean.
"""
import os, re, sys, difflib

IMP = re.compile(r'^\s*(?:public\s+)?(?:meta\s+)?import\s+(\S+)', re.M)


def closure(root_dir, root_mod):
    def path(m):
        return os.path.join(root_dir, *m.split('.')) + '.lean'
    graph, parent, stack = {}, {root_mod: None}, [root_mod]
    while stack:
        m = stack.pop()
        if m not in graph:
            p = path(m)
            graph[m] = [] if not os.path.exists(p) else [
                x for x in IMP.findall(open(p, encoding='utf-8').read()) if os.path.exists(path(x))]
        for x in graph[m]:
            if x not in parent:
                parent[x] = m
                stack.append(x)
    return parent


def chain(parent, target):
    out = []
    while target:
        out.append(target)
        target = parent[target]
    return out


def masked(p):
    """Token stream with every identifier replaced by ID: ignores names, spacing and line wrapping."""
    text = re.sub(r"[A-Za-z_][A-Za-z0-9_.\u2080-\u2089']*", 'ID', open(p, encoding='utf-8').read())
    return text.split()


def heads(p):
    """Masked theorem statements (signature up to ':='), in order."""
    t = open(p, encoding='utf-8').read()
    return [re.sub(r"[A-Za-z_][A-Za-z0-9_.\u2080-\u2089']*", 'ID', re.sub(r'\s+', ' ', m.group(1))).strip()
            for m in re.finditer(r'^theorem \S+(.*?):= ', t, re.M | re.S)]


def main(alp, gln):
    print('== 12 Dec release, project-zeros')
    erh = 'Statements.ExtendedRiemannHypothesisProvedB'
    par = closure(alp, erh)
    total = sum(1 for _, _, fs in os.walk(alp) for f in fs if f.endswith('.lean'))
    print(f'{erh}: imports {len(par)} of {total} modules')
    for t, what in [('P.M64375', 'spectral points on placed tensors (structure v412880), NonTree (w219943)'),
                    ('P.M29854', 'Strassen degeneration of the triangle tensor (w458088)'),
                    ('P.M00624', 'triangle half-perimeter bound (w682330)'),
                    ('P.M91195', 'existence by contradiction (w423685)'),
                    ('P.M44547', 'explicit use: w569298 := let <c> := w423685.w549186 ...')]:
        print(f'  {t:10} in closure: {t in par}  steps: {len(chain(par, t)) - 1 if t in par else "-"}  [{what}]')

    print('== gln, 29 Dec')
    arith = os.path.dirname(os.path.dirname(os.path.abspath(alp)))  # .../Arithmetic
    b = os.path.join(gln, 'AbcConjecture', 'Foundations', 'Spectral', 'ChainRule', 'StrassenDegeneration.lean')
    lb = masked(b)
    hb = heads(b)
    for proj in sorted(os.listdir(arith)):
        a = os.path.join(arith, proj, 'src', 'P', 'M29854.lean')
        if not os.path.exists(a):
            continue
        la = masked(a)
        r = difflib.SequenceMatcher(None, la, lb, autojunk=False).ratio()
        print(f'  {proj:20} M29854.lean vs gln StrassenDegeneration.lean: token ratio {r:.3f}, '
              f'theorem statements identical: {heads(a) == hb} ({len(hb)} theorems)')
    for f, needle in [('AbcConjecture/Foundations/Models/Tensor.lean', 'def NonTree'),
                      ('AbcConjecture/Foundations/DiagonalArgument.lean', 'theorem noRingIdentity'),
                      ('AbcConjecture/Foundations/Spectral/Plane.lean', 'theorem NonTree.plane')]:
        txt = open(os.path.join(gln, *f.split('/')), encoding='utf-8').read()
        print(f'  {f}: contains "{needle}": {needle in txt}')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
