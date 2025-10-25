def sum_of_multiplied_variables(x):
    toplam = 0
    for i in range (len(x[0])):
        toplam += x[0][i] * x[1][i]
    return toplam

def sum_of_squared_variables(x):
    toplam = 0
    for i in range(len(x)):
        toplam += x[i] ** 2
    return toplam

def sum_of_variable(x):
    toplam = 0
    for i in range(len(x)):
        toplam += x[i]
    return toplam

def linear_regression(sum_x, sum_y, sum_xy, sum_x_squared, n):
    coefficient_a =  ((sum_y * sum_x_squared) - (sum_x * sum_xy)) / ((n * sum_x_squared) - (sum_x ** 2))
    coefficient_b =  (((n * sum_xy) - (sum_x * sum_y))) / ((n * sum_x_squared) - (sum_x ** 2))
    
    return coefficient_a, coefficient_b



X = [43, 21, 25, 42, 57, 59]
Y = [99, 65, 79, 75, 87, 81]

a, b = linear_regression(
    sum_of_variable(X), 
    sum_of_variable(Y), 
    sum_of_multiplied_variables([X, Y]), 
    sum_of_squared_variables(X), 
    len(X)
    )

print(sum_of_variable(X), sum_of_variable(Y), sum_of_multiplied_variables([X, Y]), sum_of_squared_variables(X))
print(a, b)
print(f"Denklem = {b:.2f} X + {a:.2f}")
