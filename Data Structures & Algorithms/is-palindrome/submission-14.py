class Solution:
    def isPalindrome(self, s: str) -> bool:
        def isValid(char):
            return ord('a') <= ord(char) <= ord('z') or ord('0') <= ord(char) <= ord('9') or ord('A') <= ord(char) <= ord('Z')


        l,r = 0, len(s)-1
        while l < r:
            if not isValid(s[l]):
                l+=1
                continue
            elif not isValid(s[r]):
                r-=1
                continue

            elif s[l].lower() != s[r].lower():
                return False
            r-=1
            l+=1
        return True

                
            

        