class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        mid = len(nums) // 2
        if not nums:
            return -1
        if nums[mid] == target:
            return mid
        if nums[0] <= nums[mid]:
            if nums[0] <= target < nums[mid]:
                return self.search(nums[:mid], target)
            else:
                res = self.search(nums[mid+1:], target)
                return -1 if res == -1 else mid + 1 + res
        else:
            if nums[mid] < target <= nums[-1]:
                res = self.search(nums[mid+1:], target)
                return -1 if res == -1 else mid + 1 + res
            else:
                return self.search(nums[:mid], target)
            