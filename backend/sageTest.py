from sage.all import *

# temp = ('x1, x2, x3')
# var_names = tuple(name.strip() for name in temp.split(','))
# R = PolynomialRing(QQ, names=var_names); (x1, x2, x3) = R._first_ngens(3)
# poly = (5*x1+2*x2); poly
# print(poly)
# for v in R.gens():
#     print(poly.coefficient(v))
# print(poly.constant_coefficient())


# term = f"{3*x1}**{Integer(2)}*{x2}"
# print(R(term))

str = "5*x1 + 2*x2 - 3*x3 + 7"
p2 = sage_eval(str)
print(p2)