class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        output = [0] * len(temperatures)
        #(index, temperature)
        for index, temperature in enumerate(temperatures):
            while stack:
                if stack[-1][1] < temperature:
                    output[stack[-1][0]] = index - stack[-1][0]
                    stack.pop()
                else:
                    break
            stack.append((index, temperature))
        return output