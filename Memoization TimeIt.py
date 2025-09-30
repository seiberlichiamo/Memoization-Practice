import timeit

setUp = """import math

def RecursionFibo(n):
        if n < 1:
                return 0
        elif n == 1 or n == 2:
                return 1
        else:
                return RecursionFibo(n - 1) + RecursionFibo(n - 2) - RecursionFibo(n - 8)



def TopDownFibo(n):
        arr = [-1] * (n + 1)

        if n < 1:
                arr[0] = 0
                return arr[0]
        elif n == 1 or n == 2:
                arr[n] = 1
                return arr[n]
        else:
                if arr[n] != -1:
                        return arr[n]
                
                if (n - 8) >= 0:
                        minusEight = TopDownFibo(n - 8)
                else:
                        minusEight = 0
                        
                arr[n] = TopDownFibo(n - 1) + TopDownFibo(n - 2) - minusEight
                return arr[n]

def BottomUpFibo(n):
        arr = [0] * (n + 1)

        arr[0] = 0
        arr[1] = 1
        arr[2] = 1

        for i in range (3, n + 1):
                if (n - 8) >= 0:
                        minusEight = TopDownFibo(n - 8)
                else:
                        minusEight = 0
                arr[i] = arr[i - 1] + arr[i - 2] - minusEight
                
        return arr[n]

def FunkyFunctionRecursion(n):
         if n == 1 or n ==2:
                return 1
         elif n > 1:
                return FunkyFunctionRecursion(n - 1) + (2* FunkyFunctionRecursion(n - 2)) + (6 * n) - 6

def TopDownFunk(n):
        arr = [-1] * (n + 1)

        if n == 1 or n == 2:
                arr[n] = 1
                return arr[n]
        else:
                if arr[n] != -1:
                        return arr[n]
                        
                arr[n] = TopDownFunk(n - 1) + (2* TopDownFunk(n - 2)) + (6 * n) - 6
                return arr[n]

def BottomUpFunk(n):
        arr = [0] * (n + 1)

        arr[1] = 1
        arr[2] = 1

        for i in range (3, n + 1):
                arr[i] = arr[i - 1] + (2 * arr[i - 2]) + (6 * i) - 6
                
        return arr[n]"""

if __name__ == "__main__":
        fiboRecursion = """n = 7
RecursionFibo(n)"""

        fiboTopDown = """n = 7
TopDownFibo(n)"""
        
        fiboBottomUp = """n = 7 
BottomUpFibo(n)"""

        funkRecursion = """n = 7
FunkyFunctionRecursion(n)"""

        funkTopDown = """n = 7
TopDownFunk(n)"""

        funkBottomUp = """n = 7
BottomUpFunk(n)"""

print("Fibo Recursion: ", timeit.timeit(setup = setUp, stmt = fiboRecursion, number = 10000000))
print("Fibo Top-Down: ", timeit.timeit(setup = setUp, stmt = fiboTopDown, number = 10000000))
print("Fibo Bottom-Up: ", timeit.timeit(setup = setUp, stmt = fiboBottomUp, number = 10000000))
print("Funk Recursion: ", timeit.timeit(setup = setUp, stmt = funkRecursion, number = 10000000))
print("Funk Top-Down: ", timeit.timeit(setup = setUp, stmt = funkTopDown, number = 10000000))
print("Funk Bottom-Up: ", timeit.timeit(setup = setUp, stmt = funkBottomUp, number = 10000000))
