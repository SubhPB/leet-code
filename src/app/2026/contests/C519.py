class Solution:
    '''
    4053. Minimum Operations to Make Every Element Palindromic

    You are given an integer array nums.
    In one operation, you may choose an index i and either increment or decrement nums[i] by 2.
    Return the minimum number of operations required to make every element in nums a positive palindrome. Different elements may be changed into different palindromic integers.

    Example 1:
    Input: nums = [10,12,14,16]
    Output: 9

    Constraints:
    1 <= nums.length <= 10**5
    1 <= nums[i] <= 10**9
    '''
    def minOperations(self, nums: list[int]) -> int:
        pass
    '''
    4054. Count Shadow Pairs I

    You are given an integer array nums of length n.
    A pair of indices (i, j) is called a shadow pair if all of the following conditions are satisfied:

    0 <= i < j < n
    nums[i] < nums[j]
    There does not exist an index k such that i < k < j and nums[k] < nums[i] < nums[j].
    Return the total number of shadow pairs.

    Example 1:
    Input: nums = [3,1,4,1,5]
    Output: 3

    Constraints:
    3 <= n == nums.length <= 10**5
    1 <= nums[i] <= 10**9
    '''
    def shadowPairs(self, nums: list[int]) -> int:
        pass