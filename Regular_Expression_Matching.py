class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        n = len(s)
        m = len(p)
        j = 0
        def is_equal(char_s,p,j):
            if j >= m:
                return -1
            if j + 1 < m:
                if p[j+1] == "*":
                    if char_s == p[j]:
                        return j
                    elif p[j] == ".":
                        return j
                    else:
                        return is_equal(char_s,p,j+2)
                else:
                    if char_s == p[j]:
                        j += 1
                        return j
                    elif p[j] == ".":
                        j += 1
                        return j
                    else:
                        return -1
        flag = 1
        for i in range(len(s)):
            j = is_equal(s[i],p,j)
            if j == -1:
                flag = 0
                break
        
        if flag == 1:
            return True
        else:
            return False
        
if __name__ == "__main__":
    s = "mississippi"
    p = "mis*is*p*."
    print(Solution().isMatch(s,p))


















