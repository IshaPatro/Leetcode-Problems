class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        n = len(temperatures)
        answer = [0] * n
        stack = []

        for i, T in enumerate(temperatures):
            while stack and T > temperatures[stack[-1]]:
                prev_i = stack.pop()
                answer[prev_i] = i - prev_i
            
            stack.append(i)
        
        return answer