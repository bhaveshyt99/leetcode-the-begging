class Solution:
    def secondHighest(self, s: str) -> int:
        nums = []

        for char in s:
            if char.isdigit():
                if int(char) not in nums:
                    nums.append(int(char))

        nums.sort(reverse=True)
        if len(nums)>=2:
            return nums[1]
        
        return -1
        