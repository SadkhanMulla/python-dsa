# To find maximum subarray sum using Kadane's algorithm

nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]

curr_sum = 0
max_sum = float('-inf')

for i in range(0, len(nums)):
    curr_sum += nums[i]
    max_sum = max(curr_sum, max_sum)

    if curr_sum < 0:
        curr_sum = 0

print(max_sum)