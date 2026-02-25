class Solution(object):
    def divide(self, dividend, divisor):
        """
        :type dividend: int
        :type divisor: int
        :rtype: int
        """
        # 定义常数
        MAX_INT = 2**31 - 1
        MIN_INT = -2**31
        
        # 特殊处理溢出情况
        if dividend == MIN_INT and divisor == -1:
            return MAX_INT
        negative = (dividend < 0) ^ (divisor < 0)

        dividend, divisor = abs(dividend), abs(divisor)
        res = 0
        while dividend >= divisor:
            temp_divisor, count = divisor, 1
            
            while dividend >= temp_divisor:
                temp_divisor <<= 1
                count <<= 1
            dividend -= temp_divisor
            res += count
        return -res if negative else res