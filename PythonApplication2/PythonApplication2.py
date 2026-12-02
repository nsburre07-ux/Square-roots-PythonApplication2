def get_square_root(n, tolerance=le-10):
    if n < 0:
        raise ValueError("Cannot compute square root of negative number")

    #Initial guess
    x = n /2.0 if n > 1 else 1.0

    while True:
        #Iterative formula
        root = 0.5 * (x + n / x)

        #Check if the difference is within tolerance
        if abs (root - x) < tolerance:
            return root
        x = root

#Example usage:
number = 25
print(f"square root of {number} is {get_square_root(number)}")
