# Greedy Algorithms


# Activity Selection Problem
def select_activities(start_times, finish_times):
    if len(start_times) != len(finish_times):
        raise ValueError("Start and finish lists must have equal lengths")

    activities = list(zip(start_times, finish_times))
    activities.sort(key=lambda activity: activity[1])

    selected = []
    last_finish_time = float("-inf")

    for start, finish in activities:
        if start >= last_finish_time:
            selected.append((start, finish))
            last_finish_time = finish

    return selected


# Fractional Knapsack Problem
def fractional_knapsack(items, capacity):
    """
    Each item is a pair: (value, weight).
    An item can be taken in fractions.
    """
    if capacity < 0:
        raise ValueError("Capacity cannot be negative")

    for value, weight in items:
        if weight <= 0:
            raise ValueError("Item weights must be positive")

    items_by_value = sorted(
        items,
        key=lambda item: item[0] / item[1],
        reverse=True
    )

    total_value = 0
    remaining_capacity = capacity
    chosen_items = []

    for value, weight in items_by_value:
        if remaining_capacity == 0:
            break

        amount_to_take = min(weight, remaining_capacity)
        fraction = amount_to_take / weight

        total_value += value * fraction
        chosen_items.append((value, weight, fraction))
        remaining_capacity -= amount_to_take

    return total_value, chosen_items


# Job Sequencing with Deadlines
def job_sequencing(jobs):
    """
    Each job is a dictionary with:
    'id' (name), 'deadline' (latest slot), and 'profit'.
    Returns the scheduled job IDs and total profit.
    """
    if not jobs:
        return [], 0

    jobs_by_profit = sorted(
        jobs,
        key=lambda job: job["profit"],
        reverse=True
    )

    latest_deadline = max(job["deadline"] for job in jobs)
    slots = [None] * latest_deadline
    total_profit = 0

    for job in jobs_by_profit:
        # Place the job in the latest free slot before its deadline.
        last_slot = min(job["deadline"], latest_deadline) - 1

        for slot in range(last_slot, -1, -1):
            if slots[slot] is None:
                slots[slot] = job["id"]
                total_profit += job["profit"]
                break

    scheduled_jobs = [job_id for job_id in slots if job_id is not None]
    return scheduled_jobs, total_profit


# Minimum Number of Coins
def minimum_coins(coins, amount):
    """
    Return a minimum-coin solution for any positive coin values.
    Returns None if the amount cannot be made from the given coins.
    """
    if amount < 0:
        raise ValueError("Amount cannot be negative")
    if any(coin <= 0 for coin in coins):
        raise ValueError("Coin values must be positive")

    # Dynamic programming makes this work for arbitrary coin values.
    best = [float("inf")] * (amount + 1)
    previous_coin = [None] * (amount + 1)
    best[0] = 0

    for current_amount in range(1, amount + 1):
        for coin in coins:
            if coin <= current_amount:
                if best[current_amount - coin] + 1 < best[current_amount]:
                    best[current_amount] = best[current_amount - coin] + 1
                    previous_coin[current_amount] = coin

    if best[amount] == float("inf"):
        return None

    chosen_coins = []
    current_amount = amount

    while current_amount > 0:
        coin = previous_coin[current_amount]
        chosen_coins.append(coin)
        current_amount -= coin

    return chosen_coins


# Assign Cookies Problem
def assign_cookies(children, cookies):
    """
    Each child has a greed value and each cookie has a size.
    Return the maximum number of children who can get a cookie.
    """
    greed_values = sorted(children)
    cookie_sizes = sorted(cookies)

    child_index = 0
    cookie_index = 0

    while child_index < len(greed_values) and cookie_index < len(cookie_sizes):
        if cookie_sizes[cookie_index] >= greed_values[child_index]:
            child_index += 1
        cookie_index += 1

    return child_index


# Example usage
if __name__ == "__main__":
    starts = [1, 3, 0, 5, 8, 5]
    finishes = [2, 4, 6, 7, 9, 9]
    print("Selected activities:", select_activities(starts, finishes))

    items = [(60, 10), (100, 20), (120, 30)]
    value, chosen = fractional_knapsack(items, 50)
    print("Fractional knapsack value:", value)
    print("Items taken (value, weight, fraction):", chosen)

    jobs = [
        {"id": "A", "deadline": 2, "profit": 100},
        {"id": "B", "deadline": 1, "profit": 19},
        {"id": "C", "deadline": 2, "profit": 27},
        {"id": "D", "deadline": 1, "profit": 25},
        {"id": "E", "deadline": 3, "profit": 15},
    ]
    scheduled, profit = job_sequencing(jobs)
    print("Scheduled jobs:", scheduled)
    print("Total job profit:", profit)

    print("Coins for 11:", minimum_coins([1, 5, 7], 11))
    print("Children with cookies:", assign_cookies([1, 2, 3], [1, 1]))