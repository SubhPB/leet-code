class Solution:
    '''
    4062. Transform Array Using Pair Operations

    You are given two integer arrays source and target.
    In one operation, you may choose two distinct indices i and j in source, along with any integer delta. Then update source as follows:
    source[i] = source[i] + source[j] - delta
    source[j] = delta
    Return true if it is possible to make source equal to target after performing the operation any (including zero) number of times. Otherwise, return false.

    Example 1:
    Input: source = [1,2,3], target = [0,2,4]
    Output: true
    
    Constraints:
    2 <= source.length == target.length <= 10**5
    -109 <= source[i], target[i] <= 10**9
    '''
    def canTransform(self, source: list[int], target: list[int]) -> bool:
        return sum(source)==sum(target)
    '''
    4063. Longest Subarray Divisible by K with At Most One Negation I

    You are given an integer array nums and an integer k.
    A subarray is valid if its sum is divisible by k, or can become divisible by k by negating one element within that subarray.
    Negating an element means replacing its value x with -x.
    Return the length of the longest valid subarray. If no valid subarray exists, return 0.

    Example 1:
    Input: nums = [4,1,2], k = 3
    Output: 3

    Explanation:
    The sum of the entire array is 7, and 7 % 3 = 1, so it is not divisible by k = 3.
    Negating nums[2] = 2 changes the sum to 4 + 1 − 2 = 3, which is divisible by k.
    Therefore, the entire array is a valid subarray, giving a length of 3.

    Constraints:
    1 <= nums.length <= 1000
    -105 <= nums[i] <= 10**5
    1 <= k <= 10**5
    '''
    def longestSubarray(self, nums: list[int], k: int) -> int:
        n=len(nums)
        pfx=[0]*(n+1)
        for i in range(1,n+1):
            pfx[i]+=pfx[i-1]+nums[i-1]
        for l in range(n,0,-1):
            for i in range(n-l+1):
                x=pfx[i+l]-pfx[i]
                if not x%k: return l
                for j in range(i,i+l):
                    if not (x-2*nums[j])%k:
                        return l
        return 0
    '''
    4064. Longest Subarray Divisible by K with At Most One Negation II

    You are given an integer array nums and an integer k.
    A subarray is valid if its sum is divisible by k, or can become divisible by k by negating one element within that subarray.
    Negating an element means replacing its value x with -x.
    Return the length of the longest valid subarray. If no valid subarray exists, return 0.

    Example 1:
    Input: nums = [4,1,2], k = 3
    Output: 3

    Explanation:
    The sum of the entire array is 7, and 7 % 3 = 1, so it is not divisible by k = 3.
    Negating nums[2] = 2 changes the sum to 4 + 1 − 2 = 3, which is divisible by k.
    Therefore, the entire array is a valid subarray, giving a length of 3.

    Constraints:
    1 <= nums.length <= 10**5​​​​​​​
    -105 <= nums[i] <= 10**5
    1 <= k <= 3000
    '''
    def longestSubarray(self, nums: list[int], k: int) -> int:
        n = len(nums)

        left = [n] * k
        left[0] = -1

        res = 0
        total = 0

        # Your original prefix sum approach
        for i, num in enumerate(nums):
            total = (total + num) % k

            if left[total] == n:
                left[total] = i
            else:
                res = max(res, i - left[total])

        right = [(0, n)]
        seen = {0}

        # Number of right remainders already processed
        # for each possible value of temp
        done = [0] * k

        r_total = 0

        for i in range(n - 1, -1, -1):
            temp = (total - 2 * nums[i]) % k

            # Only process newly discovered remainders
            for r_mod, end in right[done[temp]:]:
                l_mod = (temp - r_mod) % k
                j = left[l_mod]

                if j < i:
                    res = max(res, end - j - 1)

            # Remember our progress
            done[temp] = len(right)

            r_total = (r_total + nums[i]) % k

            if r_total not in seen:
                seen.add(r_total)
                right.append((r_total, i))

        return res