class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        temp=""

        for word in words:
            temp+=word
            if temp==s:
                return True
        return False        