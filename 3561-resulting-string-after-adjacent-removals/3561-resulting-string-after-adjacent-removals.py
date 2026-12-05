class Solution:
    def resultingString(self, s: str) -> str:
        stack=[]

        for ch in s:
            if stack:
                if abs(ord(ch)-ord(stack[-1]))==1:
                    stack.pop()
                elif ch=="a" and stack[-1]=="z" or ch=="z" and stack[-1]=="a":
                    stack.pop()
                else:
                    stack.append(ch)
            else:
                stack.append(ch)
        
        return "".join(stack)
        