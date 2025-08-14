from sage.all import PolynomialRing, LaurentPolynomialRing, QQ, ideal, CommutativeRing, RingElement, Integer
from typing import List, Tuple, Set
# x,y,z = QQ['x,y,z'].gens()


# grobner basis test run
P = PolynomialRing(QQ, Integer(3), order='lex', names=('x1', 'x2', 'x3'))
(x1, x2, x3) = P._first_ngens(3)
I = ideal([x1**Integer(3) + x2*x3 - Integer(1),  x1**Integer(2) + x2**Integer(2) - Integer(1)])
B = I.groebner_basis()
print(B)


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


def createMatrix(rows: int, cols: int, basis: List[RingElement], non_aux_generator: Tuple):
    matrix = []
    for i in range (rows):
        index = 0
        matrix.append([])
        for v in non_aux_generator:
            matrix[i].append(basis[i].coefficient(v))
            index += 1
    # print(matrix)
    return matrix
            

def createAuxiliaryVariables(num_eqs: int):
    aux_vars = ()
    for i in range(num_eqs):
        aux_var = "t" + str(i + 1)
        aux_vars += (aux_var,)
    aux_vars = tuple(name.strip() for name in aux_vars)
    return aux_vars


def initialFeasibleSolution(polys, aux_vars: Tuple[str], R: CommutativeRing):
    initial_feasible_matrix = []  
    for poly in polys:
        initial_feasible_matrix.append(0 - poly.constant_coefficient())

    initial_feasible_solution = 1
    for i in range(len(initial_feasible_matrix)):
        initial_feasible_solution = f"{initial_feasible_solution}*{aux_vars[i]}**{initial_feasible_matrix[i]}"

    return initial_feasible_matrix, R(initial_feasible_solution)


def createPararametricPolys(matrix, var_names, aux_vars: Tuple[str], R: CommutativeRing):
    parametric_polys = []
    for col in range(len(matrix[0])):
        parametric_term = 1
        for row in range(len(matrix)):
            parametric_term = f"{parametric_term}*{aux_vars[row]}**{matrix[row][col]}"

        term = f"{var_names[col]}-{parametric_term}"
        parametric_polys.append(R(term))

    return parametric_polys



def arrangeVars(var_names: Tuple[str], cost_function: Tuple[int]) -> Tuple[str]:
    var_cost_pairs = zip(var_names, cost_function)
    sorted_var_cost_pairs = sorted(var_cost_pairs, key=lambda x: x[1], reverse=True)
    sorted_vars = tuple(var for var, cost in sorted_var_cost_pairs)
    return sorted_vars



def main():

    # Initialize the polynomial ring with user-defined variable names
    temp_names = input("Enter the names of the variables (comma-separated): ")
    var_names = tuple(name.strip() for name in temp_names.split(','))
    var_names_check = set(var_names)
    cost_function = input("Enter the cost function (comma-separated): ")
    cost_function = tuple(int(name.strip()) for name in cost_function.split(','))
    var_names = arrangeVars(var_names, cost_function)
    print(var_names_check)

    # Get number of equations to initialise necessary aux variables
    num_eqs = int(input("Enter the number of equations: "))

    aux_vars = createAuxiliaryVariables(num_eqs)
    print(aux_vars)
    # var_names = aux_vars + var_names

    R = PolynomialRing(QQ, order='lex', names=(aux_vars + var_names))
    # R = LaurentPolynomialRing(QQ, names=(aux_vars + var_names), order='lex') #check


    generator = R.gens()
    non_aux_generator = generator[len(aux_vars):]  # Skip auxiliary variables for polynomial input
    print(non_aux_generator)


    # Prompt the user for polynomial inputs and check them
    user_polys = []
    for i in range(num_eqs):
        poly_input = input(f"Enter polynomial {i + 1} (in terms of {', '.join(var_names)}): ")
        if checkPolynomial(poly_input, R, var_names_check):
            user_polys.append(poly_input)
        else:
            raise ValueError("Invalid polynomial input. Please ensure it is linear and uses the defined variables.")

    

    # Create the ideal and compute the Groebner basis
    polys = [R(poly) for poly in user_polys]
    II = ideal(polys)
    BB = II.groebner_basis()
    print("The Groebner basis is:")
    print(BB)

    print(polys)
    matrix = createMatrix(num_eqs, len(var_names), polys, non_aux_generator)
    print("The matrix is:")
    print(matrix)

    initial_feasible_matrix, initial_feasible_solution = initialFeasibleSolution(polys, aux_vars, R)
    print("Initial feasible matrix:", initial_feasible_matrix)
    print("Initial feasible solution:", initial_feasible_solution)

    parametric_polys = createPararametricPolys(matrix, var_names, aux_vars, R)
    print("Parametric polynomials:", parametric_polys)

    I = ideal(parametric_polys)
    B = I.groebner_basis()
    print("The Groebner basis of the parametric polynomials is:")
    print(B)

    reduced_solution = initial_feasible_solution.reduce(B)
    print("Reduced solution:", reduced_solution)


if __name__ == "__main__":
    main()


    
# print(PP.gens())
# add auxiliary variables - done
# fix matrix creation now has 2 additional columns dumbass bug - done
# create new ideal of equations using matrix - done
# compute Groebner basis



#api layouts
    # something for input - setup cost function
    # seperate api to compute