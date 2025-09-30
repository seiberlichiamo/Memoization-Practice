import math

"""Basic Recursion method for the Modified Fibonacci Sequence
        Param: n is the value being inputted into the sequence

        Return: The output based on the input n."""
def RecursionFibo(n):
        if n < 1:
                return 0
        elif n == 1 or n == 2:
                return 1
        else:
                return RecursionFibo(n - 1) + RecursionFibo(n - 2) - RecursionFibo(n - 8)


"""Top-down with Memoization for the Modified Fibonacci Sequence
        Param: n is the value being inputted into the sequence

        Return: the output based on input n"""
def TopDownFibo(n):
        """Establishes array"""
        arr = [-1] * (n + 1)

        """Base conditions"""
        if n < 1:
                arr[0] = 0
                return arr[0]
        elif n == 1 or n == 2:
                arr[n] = 1
                return arr[n]
        else:
                if arr[n] != -1:
                        return arr[n]
                
                """Controls the n - 8 term in case it goes negative"""
                if (n - 8) >= 0:
                        minusEight = TopDownFibo(n - 8)
                else:
                        minusEight = 0
                        
                """Computes final sequence"""
                arr[n] = TopDownFibo(n - 1) + TopDownFibo(n - 2) - minusEight
                return arr[n]


"""Bottom-Up Memoization for Modified Fibonacci Sequence
        Param: n is the value being inputted into the sequence

        Return: the output based on input n"""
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


"""Recursion for the strange function
        Param: n is the value being inputted into the sequence

        Return: the output based on input n"""
def FunkyFunctionRecursion(n):
         if n == 1 or n ==2:
                return 1
         elif n > 1:
                return FunkyFunctionRecursion(n - 1) + (2* FunkyFunctionRecursion(n - 2)) + (6 * n) - 6


"""Top-down with Memoization for the funky function
        Param: n is the value being inputted into the sequence

        Return: the output based on input n"""
def TopDownFunk(n):
        """Establishes array"""
        arr = [-1] * (n + 1)

        """Base conditions"""
        if n == 1 or n == 2:
                arr[n] = 1
                return arr[n]
        else:
                if arr[n] != -1:
                        return arr[n]
                        
                """Computes final sequence"""
                arr[n] = TopDownFunk(n - 1) + (2* TopDownFunk(n - 2)) + (6 * n) - 6
                return arr[n]

"""Bottom-Up Memoization for Funky Function
        Param: n is the value being inputted into the sequence

        Return: the output based on input n"""
def BottomUpFunk(n):
        arr = [0] * (n + 1)

        arr[1] = 1
        arr[2] = 1

        for i in range (3, n + 1):
                arr[i] = arr[i - 1] + (2 * arr[i - 2]) + (6 * i) - 6
                
        return arr[n]

if __name__ == "__main__":
        n = 4
        print("Fibo Recursion: ", RecursionFibo(n))
        print("Top Down Fibo: ", TopDownFibo(n))
        print("Bottom-up Fibo: ", BottomUpFibo(n))

        print("Funky Function Recursion: ", FunkyFunctionRecursion(n))
        print("Top Down Funky: ", TopDownFunk(n))
        print("Bottom-up Funky: ", BottomUpFunk(n))
