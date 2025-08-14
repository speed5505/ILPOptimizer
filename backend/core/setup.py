from sage.all import PolynomialRing, QQ, ideal, CommutativeRing, RingElement, Integer
from typing import List, Tuple, Set


def checkPolynomial(poly_input: List[str], R: CommutativeRing, var_names_check: Set):
    try:
        poly = R(poly_input)
        if poly.degree() != 1:
            raise ValueError("The polynomial must be linear.")
        polynomial = R(poly)
        poly_vars_used = set(str(var) for var in polynomial.variables())
        print(poly_vars_used)
        if not poly_vars_used.issubset(var_names_check):
            raise ValueError(f"Polynomial uses variables not in the defined set: {poly_vars_used - var_names_check}")
    except ValueError as e:
        print(f"Error: {e}")
        return False
    return True


def createMatrix(rows, cols, basis, non_aux_generator):
    matrix = []
    for i in range (rows):
        index = 0
        matrix.append([])
        for v in non_aux_generator:
            matrix[i].append(basis[i].coefficient(v))
            index += 1
    # print(matrix)
    return matrix
            

def createAuxiliaryVariables(num_eqs):
    aux_vars = ()
    for i in range(num_eqs):
        aux_var = "t" + str(i + 1)
        aux_vars += (aux_var,)

    aux_vars = tuple(name.strip() for name in aux_vars)
    # print(aux_vars)
    return aux_vars


def initialFeasibleSolution(polys, aux_vars, R):
    initial_feasible_matrix = []  
    for poly in polys:
        initial_feasible_matrix.append(0 - poly.constant_coefficient())

    initial_feasible_solution = 1
    for i in range(len(initial_feasible_matrix)):
        initial_feasible_solution = f"{initial_feasible_solution}*{aux_vars[i]}**{initial_feasible_matrix[i]}" # Using ** for exponentiation in Sage

    return initial_feasible_matrix, R(initial_feasible_solution)


def createPararametricPolys(matrix, var_names, aux_vars, R):
    parametric_polys = []
    for col in range(len(matrix[0])):
        parametric_term = 1
        for row in range(len(matrix)):
            parametric_term = f"{parametric_term}*{aux_vars[row]}**{matrix[row][col]}"

        term = f"{var_names[col]}-{parametric_term}"
        parametric_polys.append(R(term))

    return parametric_polys


def arrangeVars(var_names: Tuple[str, ...], cost_function: Tuple[int, ...]) -> Tuple[str, ...]:
    var_cost_pairs = zip(var_names, cost_function)
    sorted_var_cost_pairs = sorted(var_cost_pairs, key=lambda x: x[1], reverse=True)
    sorted_vars = tuple(var for var, cost in sorted_var_cost_pairs)
    return sorted_vars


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




# have compute solution call a check validity funtion for the polynomials