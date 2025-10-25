def calculate_mean(X):
    return sum(X) / len(X)

def show_equation(*b):
    print(f"Oluşturulan Denklem => Y = {b[0]:.2F} + {b[1]:.2f} X1 + {b[2]:.2f} X2")

def calculate_Snn(X):
    gen = ((variable - calculate_mean(X)) ** 2 for variable in X)
    return sum(gen)

def calculate_Snm(V): 
    gen = ((V[0][i] - calculate_mean(V[0])) * (V[1][i] - calculate_mean(V[1])) for i in range(len(V[0])))
    return sum(gen)

def apply_mlr(X1, X2, Y):
    b1 = ( (calculate_Snn(X2) * calculate_Snm([X1, Y])) - (calculate_Snm([X1, X2]) * calculate_Snm([X2, Y])) ) / ( (calculate_Snn(X1) * calculate_Snn(X2) - (calculate_Snm([X1, X2]) ** 2 )) )
    b2 = ( (calculate_Snn(X1) * calculate_Snm([X2, Y])) - (calculate_Snm([X1, X2]) * calculate_Snm([X1, Y])) ) / ( (calculate_Snn(X1) * calculate_Snn(X2) - (calculate_Snm([X1, X2]) ** 2 )) )
    b0 = calculate_mean(Y) - (b1 * calculate_mean(X1)) - (b2 * calculate_mean(X2)) 
    show_equation(b0, b1, b2)

def main():
    X1 = [23,26,30,34,43,48,52,57,58]
    X2 = [1,2,3,4,5,6,7,8,9]
    Y = [651,762,856,1063,1190,1298,1421,1440,1518]
    apply_mlr(X1, X2, Y)




if __name__ == "__main__":
    main()