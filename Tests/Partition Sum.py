def can_partition(nums):
    total_sum = sum(nums)

    # If the total sum is odd, we cannot split it into two equal integer halves
    if total_sum % 2 != 0:
        return False

    target_sum = total_sum // 2
    
    # dp[i] will be True if a subset with sum 'i' can be formed
    dp = [False] * (target_sum + 1)
    dp[0] = True

    for num in nums:
        # We iterate backwards to ensure each number is only used once
        # (similar to the 0/1 Knapsack optimization)
        for curr_sum in range(target_sum, num - 1, -1):
            dp[curr_sum] = dp[curr_sum] or dp[curr_sum - num]
            
            # Optimization: If we found the target, we can exit early
            if dp[target_sum]:
                return True

    return dp[target_sum]

# --- Main Function ---
if __name__ == "__main__":
    # Test Case 1: Possible [1, 5, 5] and [11]
    input1 = [1, 5, 11, 5]
    
    # Test Case 2: Impossible
    input2 = [1, 2, 3, 5]
    
    # Test Case 3: Simple match
    input3 = [2, 2]

    print(f"Input: {input1} -> Can partition: {can_partition(input1)}")
    print(f"Input: {input2} -> Can partition: {can_partition(input2)}")
    print(f"Input: {input3} -> Can partition: {can_partition(input3)}")