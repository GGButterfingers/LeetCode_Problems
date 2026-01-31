from collections import defaultdict

def find_subarray(arr):
    n = len(arr)
    current_sum = 0
    counter = 0

    # dictionary to store the frequency of prefix sums
    # defaultdict(int) initializes new keys with a value of 0
    mp = defaultdict(int)

    for i in range(n):
        # Update current prefix sum
        current_sum += arr[i]

        # Case 1: If prefix sum is 0, we found a subarray starting from index 0
        if current_sum == 0:
            counter += 1

        # Case 2: If this prefix sum has been seen before, it means the 
        # subarray between the previous occurrence and here sums to 0.
        if current_sum in mp:
            counter += mp[current_sum]

        # Store/Increment the count of this prefix sum in the map
        mp[current_sum] += 1

    return counter

# --- Main Function ---
if __name__ == "__main__":
    # Test Case 1: Simple zeros and cancels
    input1 = [0, 0, 5, 5, 0, 0]
    # Test Case 2: Subarrays within subarrays
    input2 = [6, -1, -3, 4, -2, 2, 4, 6, -12, -7]
    # Test Case 3: No zero subarrays
    input3 = [1, 2, 3]

    print(f"Input: {input1} -> Zero-sum subarrays: {find_subarray(input1)}")
    print(f"Input: {input2} -> Zero-sum subarrays: {find_subarray(input2)}")
    print(f"Input: {input3} -> Zero-sum subarrays: {find_subarray(input3)}")