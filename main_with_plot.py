
# import matplotlib.pyplot as plt

# def f(x: float) -> float:
#     return (x + 3) ** 2


# def df_dx(x: float) -> float:
#     return 2 * (x + 3)

# curve = []

# x_0 = float(input("Enter initial value for 'x' (x_0): "))
# n = int(input("Enter max. number of steps: "))
# step_size = float(input("Enter step size: "))
# curve.append((x_0, f(x_0)))

# x_t = x_0
# for i in range(n):
#     grad = df_dx(x_t)
#     x_t += -step_size * df_dx(x_t)
#     print(f"At step {i + 1}, f(x) = {f(x_t)} and df/dx(x) = {grad}")
#     curve.append((x_t, f(x_t)))
    
# # plot the curve to show the convergence (optional)
# x, y = zip(*curve)
# plt.scatter(x, y)
# plt.show()


import matplotlib.pyplot as plt
import numpy as np

# Define the function and its derivative
def f(x: float) -> float:
    return (x + 3) ** 2

def df_dx(x: float) -> float:
    return 2 * (x + 3)

# Input values
x_0 = float(input("Enter initial value for 'x' (x_0): "))
n = int(input("Enter max. number of steps: "))
step_size = float(input("Enter step size: "))

# To store the (x, f(x)) pairs for plotting the path
curve = []
curve.append((x_0, f(x_0)))

# Gradient descent loop
x_t = x_0
for i in range(n):
    grad = df_dx(x_t)
    x_t = x_t - step_size * grad
    print(f"Step {i+1}: x = {x_t:.6f}, f(x) = {f(x_t):.6f}, df/dx = {grad:.6f}")
    curve.append((x_t, f(x_t)))


# Convert the curve list to x and y lists
x_points, y_points = zip(*curve)

# Create a smooth curve for the function itself
x_vals = np.linspace(min(x_points) - 1, max(x_points) + 1, 200)
y_vals = f(x_vals)

# Plot the function
plt.figure(figsize=(8, 5))
plt.plot(x_vals, y_vals, label="f(x) = (x + 3)²", color="blue")

# Plot the gradient descent steps
plt.scatter(x_points, y_points, color="red", label="Descent steps", zorder=5)
plt.plot(x_points, y_points, color="orange", linestyle="--", alpha=0.7)

# Highlight starting and ending points
plt.scatter(x_points[0], y_points[0], color="green", s=80, label="Start point", zorder=6)
plt.scatter(x_points[-1], y_points[-1], color="purple", s=80, label="Final point", zorder=6)

# Add labels and grid
plt.title("Gradient Descent on f(x) = (x + 3)²", fontsize=14)
plt.xlabel("x", fontsize=12)
plt.ylabel("f(x)", fontsize=12)
plt.legend()
plt.grid(True)
plt.show()



# f(x) and df_dx(x)

# f(x) returns 
# (
# 𝑥
# +
# 3
# )
# 2
# (x+3)
# 2
# .

# df_dx(x) returns the analytic derivative 
# 2
# (
# 𝑥
# +
# 3
# )
# 2(x+3).

# Inputs

# x_0 — starting point.

# n — maximum number of iterations/steps.

# step_size — the learning rate (also called α).

# curve list stores pairs (x, f(x)) for plotting the optimization path.

# Loop (for i in 0..n-1):

# Computes grad = df_dx(x_t).

# Updates x_t += -step_size * df_dx(x_t) (note: it calls df_dx(x_t) again instead of using grad).

# Prints the function value after the update and the gradient value computed before the update.

# Appends the new (x_t, f(x_t)) to curve.

# After the loop it scatters the stored points and shows the plot.