def knapsack(weights, values, capacity):
    n = len(weights)
    dp = [[0]*(capacity+1) for i in range(n+1)]
    for i in range(1, n+1):
        weight = weights[i-1]
        value = values[i-1]

        for c in range(capacity+1):
            dp[i][c] = dp[i-1][c] #не брать
            if weight <= c: #взять
                candidate = value + dp[i-1][c-weight]
                dp[i][c] = max(dp[i][c], candidate)
    selected = [] #восстановление одного из наборов
    c = capacity
    for i in range(n, 0, -1):
        if dp[i][c] != dp[i-1][c]:
            selected.append(i)
            c -= weights[i-1]
    selected.reverse()
    return dp[n][capacity], selected

weights = [1, 3, 4, 5]
values = [1, 4, 5, 7]
capacity = 7

best_value, selected = knapsack(weights, values, capacity)
total_weight = sum(weights[i-1] for i in selected)

print('Максимальная стоимость:', best_value)
print('Номера предметов:', selected)
print('Общий вес:', total_weight)