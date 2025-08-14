from sage.numerical.mip import MixedIntegerLinearProgram

# Create the MILP
p = MixedIntegerLinearProgram(maximization=False)
x = p.new_variable(integer=True)


# Explicitly set lower bounds (default is sometimes restrictive)
for i in range(4):
    p.set_min(x[i], 0)  # Make sure x[i] >= 0

# Set the objective
p.set_objective(1000 * x[0] + 100 * x[1] + 10 * x[2] + x[3])

# Add constraints
p.add_constraint(x[0] + x[1] + x[2] + x[3] == 10)
p.add_constraint(x[1] + 2 * x[2] + 3 * x[3] == 15)

# Solve the problem
p.solve()

# Get the solution
solution = p.get_values(x)
print(f"x0 = {solution[0]}, x1 = {solution[1]}, x2 = {solution[2]}, x3 = {solution[3]}")
