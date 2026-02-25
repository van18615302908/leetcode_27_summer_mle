class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        mappings = {"]":"[","}":"{",")":"("}
        for c in s:
            if c not in mappings:
                stack.append(c)
            if c in mappings:
                left = stack.pop
                if left == mappings[c]:
                    continue
                else:
                    return False
        return True