import math

def f1(x): return math.sin(x)
def f2(x): return -(x**2)
def f3(x): return -5*(x**2) + 3*x + 6

def hill_climbing(start_x, func, step_size = 0.1, max_iterations = 100):
    current_x = start_x
    current_val = func(start_x)

    print(f"Starting Hill Climbing from: {current_x}")
    for i in range(max_iterations):
        print(f"Current x : {current_x} | Current f(x) : {current_val} ")

        #Generate immediate neighbours
        left_x = current_x - step_size
        right_x = current_x + step_size

        #Compute their function values
        left_val = func(left_x)
        right_val = func(right_x)

        if left_val > current_val and left_val >= right_val:
            current_val = left_val
            current_x = left_x
        elif right_val > current_val and right_val >= left_val:
            current_val = right_val
            current_x = right_x
        else:
            print(f"Peak reached at iteration {i}")
            break

    print(f"Final Values : x = {current_x:.4f} | f(x) = {current_val:.4f}")



print("Choose equation to Maximize:\n 1. y = sin(x)\n 2. y = -x^2\n 3. y = -5x^2 + 3x + 6")
choice = input("Enter 1, 2, or 3: ")

funcs = {'1' : f1, '2' : f2, '3' : f3}

if choice in funcs:
    start_x = float(input("Enter starting value of X: "))
    hill_climbing(start_x, funcs[choice])
else:
    print("Invalid Choice!")