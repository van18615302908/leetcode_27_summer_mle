class Solution(object):
    def convert(self, s, numRows):
        """
        :type s: str
        :type numRows: int
        :rtype: str
        """
        if numRows == 1:
            return s
        
        rows = ["" for _ in range(numRows)]
        
        for i in range(len(s)):
            flag = i % (2*numRows - 2)
            if flag <= numRows:
                rows[i] += s[i]
            else:
                flag= 2 * numRows - flag
                rows[i] += s[i]
        
        output_string = ""
        for row in rows:
            output_string += row
        return output_string