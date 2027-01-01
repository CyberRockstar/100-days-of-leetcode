class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        # Check each character
        for i in s:
            if i in "({[":
                stack.append(i)

            else:
                if not stack:
                    return False

                top = stack.pop()

                # Check matching brackets
                if i == ')' and top != '(':
                    return False
                elif i == '}' and top != '{':
                    return False
                elif i == ']' and top != '[':
                    return False

        return len(stack) == 0
