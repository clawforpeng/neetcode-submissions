class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            mid = (left + right) // 2
            # print(mid, nums[mid], target)

            if nums[mid] == target:
                return mid
            
            if target < nums[mid]:
                right = mid - 1
            else:
                left = mid + 1
        
        if left > right:
            return left
        return right