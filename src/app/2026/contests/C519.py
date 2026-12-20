from collections import Counter

# cache: for P#4053
cache=[[],[]]
def dfs(idx:int,val:int,length:int):
    if idx==(length+1)//2:
        global cache
        cache[val%2].append(val)
    else:
        for x in range(0 if idx else 1,10):
            newval=val+x*10**(length-idx-1)
            if length-idx-1!=idx:
                newval+=x*10**(idx)
            dfs(idx+1,newval,length)
for length in range(1,10):
    dfs(0,0,length)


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
        ops=0
        for num in nums:
            n=len(cache[num%2])
            l=0; r=n-1
            while l<r:
                m=(l+r+1)//2
                if cache[num%2][m]<=num:
                    l=m
                else:
                    r=m-1
            # either l-th or (l+1)-th
            if l!=n-1:
                ops+=min(
                    num-cache[num%2][l],
                    cache[num%2][l+1]-num
                    )//2
            else:
                ops+=(num-cache[num%2][l])//2
        return ops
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
        res = 0
        s = []
        count = Counter()
        for a in nums:
            while s and s[-1] > a:
                count[s.pop()] -= 1
            res += len(s) - count[a]
            s.append(a)
            count[a] += 1
        return res
    '''
    4055. Count Shadow Pairs II

    You are given an integer array nums of length n.

    A pair of indices (i, j) is called a shadow pair if all of the following conditions are satisfied:
    0 <= i < j < n
    nums[i] < nums[j]
    There does not exist an index k such that i < k < j and nums[i] < nums[k] < nums[j].
    Return the total number of shadow pairs.

    Example 1:
    Input: nums = [3,1,4,2,5]
    Output: 5

    Constraints:
    3 <= n == nums.length <= 5 * 10**4
    1 <= nums[i] <= 10**9
    '''
    def shadowPairsII(self, nums: list[int]) -> int:
        inf=10**18; res=0
        for i,low in enumerate(nums):
            ceil=inf
            for high in nums[i+1:]:
                if low<high<=ceil:
                    res+=1
                    ceil=high
        return res
