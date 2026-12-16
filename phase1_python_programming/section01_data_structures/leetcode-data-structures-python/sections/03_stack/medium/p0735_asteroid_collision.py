"""LeetCode 735 (Medium). Asteroid Collision."""


class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack: list[int] = []

        for num in asteroids:
            while stack and stack[-1] > 0 > num and stack[-1] + num < 0:
                stack.pop()

            if not stack or not (stack[-1] > 0 > num):
                stack.append(num)
            elif stack[-1] + num == 0:
                stack.pop()

        return stack
