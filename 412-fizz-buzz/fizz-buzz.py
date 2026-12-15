class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        bag = []

        for i in range(1 , n+1):
            if i % 3 == 0 and i % 5 == 0:
                bag.append("FizzBuzz")
            elif i % 3 == 0:
                bag.append("Fizz")
            elif i % 5 == 0:
                bag.append("Buzz")
            else:
                bag.append(str(i))
        return bag

        