from typing import List, Tuple
from sage.all import PolynomialRing, QQ, ideal, CommutativeRing, RingElement, Integer
from core.setup import createAuxiliaryVariables, createMatrix, initialFeasibleSolution, createPararametricPolys

def computeSolution(var_names: Tuple[str, ...], polynomials: List[str], num_eqs: int) -> str:
    aux_vars = createAuxiliaryVariables(num_eqs)
    R = PolynomialRing(QQ, order='lex', names=(aux_vars + var_names))

    generator = R.gens()
    non_aux_generator = generator[len(aux_vars):]

    polys = [R(poly) for poly in polynomials]

    matrix = createMatrix(num_eqs, len(var_names), polys, non_aux_generator)

    initial_feasible_matrix, initial_feasible_solution = initialFeasibleSolution(polys, aux_vars, R)

    parametric_polys = createPararametricPolys(matrix, var_names, aux_vars, R)

    I = ideal(parametric_polys)
    B = I.groebner_basis()

    reduced_solution = initial_feasible_solution.reduce(B)

    return str(reduced_solution)

temp_names = input("Enter variable names separated by commas (e.g., x1, x2, x3): ")
var_names = tuple(name.strip() for name in temp_names.split(','))

polynomials = input("Enter polynomials separated by commas (e.g., 5*x1 + 2*x2, x1**2 + x2): ").split(',')
num_eqs = len(polynomials)

print(computeSolution(var_names, polynomials, num_eqs))

