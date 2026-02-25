class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        len_all = len(nums)
        if len_all <= 1:
            return nums
        tail = len_all - 1
        for i in range(len_all - 2, -1, -1):
            if nums[i] < nums[tail]:
                for j in range(len_all - 1, i, -1):
                    if nums[j] > nums[i]:
                        break
                nums[i], nums[j] = nums[j], nums[i]
                nums[i+1:] = sorted(nums[i+1:])
                return nums
            else:
                tail -= 1
            if i == 0:
                nums.sort()
                return nums

if __name__ == "__main__":
    s = Solution()
    print(s.nextPermutation([2,3,1]))