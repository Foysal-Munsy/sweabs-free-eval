# Upstream-only behaviour check for Mod (sympy PR 15599). No agent patch involved.
import sys; sys.path.insert(0, sys.argv[1])
from sympy import Mod, Symbol, sympify, Rational, __version__
print(__version__)
for kw in ({},{'real':True},{'integer':True}):
    i=Symbol('i',**kw)
    a=Mod(3*i,2); h=Rational(1,2)
    print(kw or 'plain','Mod(3*i,2)->',a,'| Mod(6*i,9)->',Mod(6*i,9), '| eq Mod(i,2):',a==Mod(i,2))
print('substitution i=1/2: Mod(3/2,2)=',Mod(Rational(3,2),2),' Mod(1/2,2)=',Mod(Rational(1,2),2))
print("sympify('Mod(3*i, 2)') ->",sympify('Mod(3*i, 2)'),'| symbol integer assumption:',list(sympify('Mod(3*i, 2)').free_symbols)[0].is_integer)
