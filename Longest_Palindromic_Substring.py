class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        def expand_single(s,i):
            left = i - 1
            right = i + 1
            pal_len = 1
            while left >= 0 and right <= len(s) -1:
                if s[left] == s[right]:
                    pal_len = pal_len + 1
                    left -= 1
                    right += 1
                else:
                    break
            return pal_len,s[left + 1:right]

        def expand_dupl(s,i):
            left = i - 1
            right = i + 2
            pal_len = 2
            while left >= 0 and right <= len(s) -1:
                if s[left] == s[right]:
                    pal_len = pal_len + 1
                    left -= 1
                    right += 1
                else:
                    break
            return pal_len,s[left + 1:right]
        
        longest_pal = 0
        dup_center = []
        substrings = s[0]
        for i in range(len(s) - 1 ):
            if s[i] == s[i + 1]:
                dup_center.append(i)
            temp_single,temp_string = expand_single(s,i)
            if temp_single > longest_pal:
                longest_pal = temp_single
                substrings = temp_string
        for center in dup_center:
            temp_dup,temp_string = expand_dupl(s,center)
            if temp_dup > longest_pal:
                longest_pal = temp_dup
                substrings = temp_string
        return substrings

if __name__ == "__main__":
    s = "cbbd"
    print(Solution().longestPalindrome(s))