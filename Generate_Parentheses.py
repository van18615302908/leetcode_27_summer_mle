class Solution(object):
    def generateParenthesis(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        res = []
        def backtrack(left, right, path):
            if left + right == 2 * n:
                res.append(path)
                return
            
            if left < n :
                backtrack(left + 1, right,path + "(")
            
            if right < left:
                backtrack(left,right + 1,path + ")")
            
        backtrack(0,0,"")
        return res
    
if __name__ == "__main__":
    s = Solution()
    print(s.generateParenthesis(3))