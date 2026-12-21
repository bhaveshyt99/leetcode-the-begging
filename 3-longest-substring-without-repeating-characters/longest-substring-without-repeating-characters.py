class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_lenth = 0 
        for i in range(len(s)):
            temp = ""
            for j in range(i,len(s)):
                if s[j] not in temp:
                    temp += s[j]
                else:
                    break
            if len(temp) > max_lenth:
                max_lenth = len(temp)
        return max_lenth

        