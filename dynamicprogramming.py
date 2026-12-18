# Dynamic Programming (DP)


# Climbing Stairs Problem
def climbing_stairs(number_of_steps):
    """
    Count ways to reach the top when each move is either 1 or 2 steps.
    """
    if number_of_steps < 0:
        return 0

    ways_to_previous = 1
    ways_to_current = 1

    for _ in range(2, number_of_steps + 1):
        ways_to_previous, ways_to_current = (
            ways_to_current,
            ways_to_previous + ways_to_current
        )

    return ways_to_current


# 0/1 Knapsack Problem
def zero_one_knapsack(weights, values, capacity):
    """
    Each item can be taken once or left behind.
    Returns the greatest value that fits in the capacity.
    """
    if len(weights) != len(values):
        raise ValueError("Weights and values must have equal lengths")
    if capacity < 0:
        raise ValueError("Capacity cannot be negative")

    best = [0] * (capacity + 1)

    for item_index in range(len(weights)):
        weight = weights[item_index]
        value = values[item_index]

        # Go backwards so this item is not reused.
        for current_capacity in range(capacity, weight - 1, -1):
            best[current_capacity] = max(
                best[current_capacity],
                best[current_capacity - weight] + value
            )

    return best[capacity]


# Longest Common Subsequence (LCS)
def longest_common_subsequence(first, second):
    rows = len(first) + 1
    columns = len(second) + 1
    lengths = [[0] * columns for _ in range(rows)]

    for row in range(1, rows):
        for column in range(1, columns):
            if first[row - 1] == second[column - 1]:
                lengths[row][column] = lengths[row - 1][column - 1] + 1
            else:
                lengths[row][column] = max(
                    lengths[row - 1][column],
                    lengths[row][column - 1]
                )

    # Rebuild one longest common subsequence.
    result = []
    row = len(first)
    column = len(second)

    while row > 0 and column > 0:
        if first[row - 1] == second[column - 1]:
            result.append(first[row - 1])
            row -= 1
            column -= 1
        elif lengths[row - 1][column] >= lengths[row][column - 1]:
            row -= 1
        else:
            column -= 1

    result.reverse()
    return "".join(result)


# Coin Change Problem
def coin_change_ways(coins, amount):
    """Count combinations of coins that add up to amount."""
    if amount < 0:
        return 0
    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin values must be positive")

    ways = [0] * (amount + 1)
    ways[0] = 1

    for coin in coins:
        for current_amount in range(coin, amount + 1):
            ways[current_amount] += ways[current_amount - coin]

    return ways[amount]


# Longest Increasing Subsequence (LIS)
def longest_increasing_subsequence(numbers):
    """
    Return one longest strictly increasing subsequence.
    This version uses dynamic programming.
    """
    if not numbers:
        return []

    lengths = [1] * len(numbers)
    previous_index = [-1] * len(numbers)

    for current in range(len(numbers)):
        for earlier in range(current):
            if numbers[earlier] < numbers[current]:
                if lengths[earlier] + 1 > lengths[current]:
                    lengths[current] = lengths[earlier] + 1
                    previous_index[current] = earlier

    longest_end = max(range(len(numbers)), key=lambda index: lengths[index])
    result = []

    while longest_end != -1:
        result.append(numbers[longest_end])
        longest_end = previous_index[longest_end]

    result.reverse()
    return result


# Example usage
if __name__ == "__main__":
    print("Ways to climb 5 steps:", climbing_stairs(5))

    weights = [1, 3, 4, 5]
    values = [1, 4, 5, 7]
    print("0/1 knapsack best value:", zero_one_knapsack(weights, values, 7))

    print(
        "LCS:",
        longest_common_subsequence("ABCBDAB", "BDCAB")
    )

    print("Coin change combinations:", coin_change_ways([1, 2, 5], 5))

    sequence = [10, 9, 2, 5, 3, 7, 101, 18]
    print("Longest increasing subsequence:", longest_increasing_subsequence(sequence))