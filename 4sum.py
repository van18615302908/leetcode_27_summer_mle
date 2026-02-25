class Solution(object):
    def fourSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        nums.sort()
        len_num = len(nums)
        res = []
        for i in range(len_num):
            before = i -1
            if len_num - 1 - i + 1 < 4:
                break
            for j in range(i+1, len_num - 1):
                if (j - 1) > i and nums[j] == nums[j -1]:
                    continue
                left = j + 1
                right = len_num - 1
                sum2 = nums[i] + nums[j]
                while left < right:
                    while left < right:
                        if nums[left + 1] == nums[left] and nums[right] == nums[right - 1]:
                            left += 1
                            right -= 1
                        else:
                            break
                    sum4 = sum2 + nums[left] + nums[right]
                    if sum4 < target:
                        left += 1
                    elif sum4 > target:
                        right -= 1
                    elif sum4 == target:
                        res.append([nums[i],nums[j],nums[left],nums[right]])
                        left += 1
                        right -= 1
        return res


if __name__ == "__main__":
    s = Solution()
    print(s.fourSum([1,0,-1,0,-2,2], 0))