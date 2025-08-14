
#var_names = input("Enter the variable names (comma separated): ")
var_names = "x1,x2,x3,x4"
var_names = tuple(name.strip() for name in var_names.split(','))
print(f"Variable names: {var_names}")

cost_function = input("Enter the cost function (comma seperated): ")
cost_function = tuple(int(name.strip()) for name in cost_function.split(','))
print(f"Cost function: {cost_function}")

var_cost_pairs = zip(var_names, cost_function)
sorted_var_cost_pairs = sorted(var_cost_pairs, key=lambda x: x[1], reverse=True)
sorted_vars = tuple(var for var, cost in sorted_var_cost_pairs)
print(f"Sorted variables by cost: {sorted_vars}")
