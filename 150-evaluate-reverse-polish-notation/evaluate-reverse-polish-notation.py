class Solution(object):
    def evalRPN(self, tokens):
        """
        :type tokens: List[str]
        :rtype: int
        """
        stack = []

        for ch in tokens:

            if ch not in "+-*/":
                stack.append(int(ch))

            else:
                b = stack.pop()
                a = stack.pop()

                if ch == "+":
                    result = a + b

                elif ch == "-":
                    result = a - b

                elif ch == "*":
                    result = a * b

                elif ch == "/":
                    result = abs(a) // abs(b)

                    if (a < 0) != (b < 0):
                        result = -result

                stack.append(result)

        return stack[-1]