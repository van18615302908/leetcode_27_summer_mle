class Solution(object):
    def findSubstring(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: List[int]
        """
        wod_len = len(words[0])
        word_count = len(words)
        total_len = wod_len * word_count
        words_dict ={}
        check_len = len(s) // wod_len - word_count + 1
        for word in words:
            words_dict[word] = 1
        res = []
        for i in range(check_len):
            check_string = s[i*wod_len : (i + word_count)*wod_len]
            exist_words = {}
            for j in range(word_count):
                word = check_string[j*wod_len : (j + 1)*wod_len]
                if word not in exist_words and word in words_dict:
                    exist_words[word] = 1
                else:
                    break
                
                if j == word_count - 1:
                    res.append(i * wod_len)
        return res

if __name__ == "__main__":
    s = Solution()
    print(s.findSubstring("barfoothefoobarman", ["foo","bar"]))
                
