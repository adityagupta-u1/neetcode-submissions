class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        map_char = {
            "{":"}",
            "[":"]",
            "(":")"
        }
        for ch in s:
            if stack:
                top_element = stack[-1]
                if top_element in map_char and map_char[top_element] == ch:
                    stack.pop()
                    print("New stack after pop is",stack)
                else:
                    stack.append(ch)
                    print("New stack after append",stack)
            else:
                stack.append(ch)
                print("New stack after append",stack)
        
        if len(stack) > 0:
            return False
        else:
            return True