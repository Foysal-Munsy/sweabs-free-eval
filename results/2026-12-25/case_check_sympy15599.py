# Usage: python case_check_sympy15599.py PATH_TO_SYMPY   (base commit, with or without the submitted sample-3 patch)
import sys; sys.path.insert(0,sys.argv[1])
from sympy import Mod,symbols
i=symbols('i',integer=True); e=Mod(6*i,9)
print(' Mod(6*i,9) ->',e)
print('  i, value from expression, true 6*i%9:',[(n,int(e.subs(i,n)),6*n%9) for n in range(6)])
print('  Mod(3*i,2) ->',Mod(3*i,2),'| Mod(4*i,6) ->',Mod(4*i,6), [(n,int(Mod(4*i,6).subs(i,n)),4*n%6) for n in range(4)])
