# Unmodified upstream base vs merged fix (sympy PR 15599). No agent patch involved.
import sys; sys.path.insert(0, sys.argv[1])
from sympy import Mod, symbols
i,x=symbols('i x',integer=True)
def t(s,f):
    try: r=f()
    except RecursionError: r='RecursionError'
    print('  ',s,'->',r)
t('Mod(6*i*x,4)',lambda:Mod(6*i*x,4)); t('Mod(5*i*x,3)',lambda:Mod(5*i*x,3)); t('Mod(3*i*x,2)',lambda:Mod(3*i*x,2))
t('Mod(5*i*Mod(x,3),3)',lambda:Mod(5*i*Mod(x,3),3)); t('Mod(3*Mod(i,4)*Mod(x,4),4)',lambda:Mod(3*Mod(i,4)*Mod(x,4),4)); t('Mod(6*i,9)',lambda:Mod(6*i,9))
t('value Mod(6*i,9) at i=2 vs 6*Mod(i,9) at i=2',lambda:(Mod(6*i,9).subs(i,2),(6*Mod(i,9)).subs(i,2)))
