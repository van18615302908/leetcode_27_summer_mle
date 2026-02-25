class Solution(object):
    def maxArea(self, height):
        """
        :type height: List[int]
        :rtype: int
        """
        maximum_water = 0
        # for x_1 in range(len(height)):
        #     for x_2 in range(len(height)):
        #         length_of_water = abs(x_2 - x_1)
        #         height_of_water = min(height[x_1],height[x_2])
        #         if length_of_water * height_of_water > maximum_water:
        #             maximum_water = length_of_water * height_of_water
        # return maximum_water
        left = 0
        right = len(height) - 1
        while left < right:
            temp_water = (right - left) * min(height[right],height[left])
            maximum_water = max(maximum_water,temp_water)
            if height[left] > height[right]:
                right -= 1
            else:
                left += 1
        return maximum_water
        
if __name__ == "__main__":
    solution = Solution()
    print(solution.maxArea([1,8,6,2,5,4,8,3,7]))