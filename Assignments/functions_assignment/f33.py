# 33. Check whether a string has balanced parentheses.[Stack]
# Example: "{[()]}" → True, "([)]" → False
def balanced(s):
    d = {"(": ")", "{": "}", "[": "]"}
    stack = []

    for ch in s:
        if ch in d:
            stack.append(d[ch])
        else:
            if not stack or ch != stack.pop():
                return False

    return len(stack) == 0


s = "{[()]}"
print(balanced(s))
