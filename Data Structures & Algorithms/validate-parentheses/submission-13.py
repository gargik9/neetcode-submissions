class Solution:
    def isValid(self, s: str) -> bool:
        
        hashmap = {"}":"{","]":"[",")":"("}
        stack = []

        for char in s:


                if char=="[" or char=="(" or char=="{":
                    stack.append(char)

                else:
                    if not stack:
                        return False
                    if stack:
                        char1 = stack.pop()
                        if char1!=hashmap[char]:
                            return False
                        

        return len(stack)==0
