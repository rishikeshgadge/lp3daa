def solve_knapsack():
    print("Enter The Weights")
    wt=list(map(int,input().split()))
    print("Enter The Values")
    val=list(map(int,input().split()))
    W =int(input("Enter the Capacity"))
    n = len(val) - 1
    memo = {}

    def knapsack(W, n):
        if n < 0 or W <= 0:
            return 0

        if (W, n) in memo:
            return memo[(W, n)]

        if wt[n] > W:
            result = knapsack(W, n - 1)
        else:
            result = max(val[n] + knapsack(W - wt[n], n - 1),knapsack(W, n - 1))
            
        memo[(W, n)] = result
        return result

    print(knapsack(W, n))

if __name__ == "__main__":
    solve_knapsack()
