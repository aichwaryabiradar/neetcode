class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        sign = {
            '[': ']',
            '(': ')',
            '{': '}'
        }

        if len(s) % 2 != 0:
            return False

        for ch in s:
            if ch in sign:
                stack.append(ch)

            else:
                if not stack:
                    return False

                if sign[stack[-1]] == ch:
                    stack.pop()
                else:
                    return False

        return not stack