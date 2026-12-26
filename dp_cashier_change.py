def min_coins_dp(amount, coins):
    """Find minimum coins using bottom-up Dynamic Programming."""
    dp = [float("inf")] * (amount + 1)
    dp[0] = 0
    choice = [-1] * (amount + 1)

    for a in range(1, amount + 1):
        for c in coins:
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1
                choice[a] = c

    if dp[amount] == float("inf"):
        return None

    used = []
    curr = amount
    while curr > 0:
        used.append(choice[curr])
        curr -= choice[curr]
    return used

def min_coins_greedy(amount, coins):
    """Greedy coin change (works for canonical systems, can fail otherwise)."""
    used = []
    for c in sorted(coins, reverse=True):
        while amount >= c:
            amount -= c
            used.append(c)
    return used if amount == 0 else None

if __name__ == "__main__":
    egp_coins = [1, 5, 10, 20, 50, 100, 200]
    target = 387

    dp_res = min_coins_dp(target, egp_coins)
    greedy_res = min_coins_greedy(target, egp_coins)

    print(f"Amount: {target} EGP")
    print(f"DP     -> {len(dp_res)} notes/coins: {dp_res}")
    print(f"Greedy -> {len(greedy_res)} notes/coins: {greedy_res}")
