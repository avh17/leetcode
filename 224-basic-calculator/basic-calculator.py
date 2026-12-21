class Solution:
    def calculate(self, s: str) -> int:
        i = 0

        def dfs():
            nonlocal i
            res = 0
            num = 0
            sign = 1

            while i < len(s):
                char = s[i]
                i+=1

                if char.isdigit():
                    num = num*10+int(char)
                elif char=="+" or char=="-":
                    res += num*sign
                    num = 0
                    sign = 1 if char=="+" else -1
                elif char=="(":
                    num = dfs()
                elif char==")":
                    break

            return res + sign*num
        
        return dfs()
                