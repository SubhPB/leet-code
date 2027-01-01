class Solution:
    '''
    4066. Maximum Equal Adjacent Pairs After at Most One Replacement

    You are given a 1-indexed integer array nums.
    You can choose two distinct values x and y and perform the following operation at most once:
    Replace every occurrence of x in nums with y.
    Return the maximum possible number of pairs of adjacent elements that are equal after performing the operation.

    Example 1:
    Input: nums = [1,2,3,2]
    Output: 2

    Constraints:
    2 <= nums.length <= 10**5
    1 <= nums[i] <= 10**9
    '''
    def maxEqualAdjacentPairs(self, nums: list[int]) -> int:
        dt={}
        temp=0
        n=len(nums)
        for i in range(1,n):
            key=(nums[i-1],nums[i])
            if key not in dt: dt[(nums[i-1],nums[i])]=0
            dt[key]+=1
            if nums[i-1]==nums[i]:
                temp+=1
        res=temp    
        for i in range(1,n):
            num1,num2=nums[i-1],nums[i]
            if num1!=num2:
                res=max(
                    res,
                    temp
                    +dt.get((num1,num2),0)
                    +dt.get((num2,num1),0)
                )
        return res