class Solution:
    def secondHighest(self, s: str) -> int:

        largest = -1
        second = -1

        for ch in s:
            if ch >= '0' and ch <= '9':

                digit = int(ch)

                if digit > largest:
                    second = largest
                    largest = digit

                elif digit < largest and digit > second:
                    second = digit

        return second