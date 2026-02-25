class Solution(object):
    def searchRange(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        left, right = 0, len(nums) - 1
        if len(nums) == 1 and nums[0] == target:
            return [0,0]
        position = -1
        while left <= right:
            mid = (right + left) // 2
            if nums[mid] == target:
                position = mid 
                break
            elif nums[mid] > target:
                right = mid - 1
            else:
                left = mid + 1 
        if position == -1:
            return [-1,-1]
        res_left ,res_right = position,position
        while res_left - 1 >= 0:
            if nums[res_left - 1] == target:
                res_left -= 1
            else:
                break
        while res_right + 1 < len(nums):
            if nums[res_right + 1] == target:
                res_right += 1
            else:
                break
        return [res_left, res_right]