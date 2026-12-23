class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        if total % 2 == 1:
            return False
        target = total // 2
        memo = [[-1] * len(nums) for _ in range(target + 1)]

        def rec(sum1: int, i: int) -> bool:
            if sum1 == target:
                return True
            if i == len(nums) or sum1 > target:
                return False
            
            if memo[sum1][i] != -1:
                return memo[sum1][i]
            
            sol = rec(sum1 + nums[i], i + 1) or rec(sum1, i + 1)
            memo[sum1][i] = sol
            return sol
        
        return rec(0, 0)