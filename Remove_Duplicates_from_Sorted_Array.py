class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        if not nums:
            return 0
        i = 0
        duplicate = []
        before = nums[0]
        for j in range(1, len(nums)):
            if nums[j] != before:
                i += 1
                before = nums[j]
                duplicate.append(nums[j])
        for k in range(len(duplicate)):
            nums.remove(duplicate[k])
            nums.append("_")