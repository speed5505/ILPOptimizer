from sage.all import MixedIntegerLinearProgram, PolynomialRing, QQ
from typing import List, Set


def checkPolynomial(poly_input: str, R, var_names_check: Set[str]):
    try:
        poly = R(poly_input)
        if poly.degree() > 1:
            raise ValueError("The polynomial must be linear.")
        poly_vars_used = set(str(var) for var in poly.variables())
        if not poly_vars_used.issubset(var_names_check):
            raise ValueError(f"Polynomial uses undefined variables: {poly_vars_used - var_names_check}")
    except ValueError as e:
        print(f"Error: {e}")
        return False
    return True


def convert_poly_to_milp_constraint(poly, generator, x):
    expr = 0
    for i, var in enumerate(generator):
        coeff = poly.coefficient(var)
        expr += coeff * x[i]
    rhs = -poly.constant_coefficient()
    print(f"Converted polynomial to MILP constraint: {expr} , rhs = {rhs}")
    return expr == rhs


# User input
temp_names = input("Enter the names of the variables (comma-separated): ")
var_names = tuple(name.strip() for name in temp_names.split(','))
var_names_check = set(var_names)

cost_function = input("Enter the cost function (comma-separated): ")
cost_function = tuple(int(name.strip()) for name in cost_function.split(','))

num_eqs = int(input("Enter the number of equations: "))

# Create Ring
R = PolynomialRing(QQ, order='lex', names=var_names)
generator = R.gens()

# Create MILP
p = MixedIntegerLinearProgram(maximization=False)
x = p.new_variable(integer=True)

for i in range(len(generator)):
    p.set_min(x[i], 0)

# Set objective
p.set_objective(sum(cost * x[i] for i, cost in enumerate(cost_function)))

# Get constraints
user_polys = []
for i in range(num_eqs):
    poly_input = input(f"Enter polynomial {i + 1} (in terms of {', '.join(var_names)}): ")
    if checkPolynomial(poly_input, R, var_names_check):
        user_polys.append(R(poly_input))
    else:
        raise ValueError("Invalid polynomial input.")

for poly in user_polys:
    p.add_constraint(convert_poly_to_milp_constraint(poly, generator, x))

# Solve
p.solve()

# Display results
solution = p.get_values(x)
for i, var in enumerate(var_names):
    print(f"{var} = {solution[i]}")
