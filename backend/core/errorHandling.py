from typing import List, Tuple, Set
from sage.all import PolynomialRing, CommutativeRing, RingElement, QQ


def checkPolynomial(poly_input: List[str], R: CommutativeRing, var_names_check: Set) -> bool:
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


# Function to check if the equations are valid
def checkEquations(equations: List[str], variables: Tuple[str, ...]) -> bool:
    RR = PolynomialRing(QQ, variables)
    var_names_check = set(variables)

    for eq_str in equations:
        try:
            eq = RR(eq_str)
        except (TypeError, ValueError, SyntaxError) as e:
            print(f"Error: Unable to parse equation '{eq_str}': {e}")
            return False

        if eq.degree() != 1:
            print(f"Error: Equation '{eq}' is not linear.")
            return False

        eq_vars_used = set(str(var) for var in eq.variables())
        if not eq_vars_used.issubset(var_names_check):
            print(f"Error: Equation '{eq}' uses variables not in the defined set: {eq_vars_used - var_names_check}")
            return False

    return True



# This function checks if the cost function is valid, i.e., it contains only integers.
def checkCostFunction(cost_function: Tuple[str, ...]) -> bool:
    for term in cost_function:
        if not term.isdigit():
            return False
    return True