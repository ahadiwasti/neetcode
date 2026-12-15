class Solution:
    def validPalindrome(self, s: str) -> bool:
        def isPalindrom(le,ri):
            while le< ri:
                if s[le].lower() != s[ri].lower():
                    return False
                
                le+=1
                ri-=1

            return True
            



        l,r = 0, len(s)-1

        while l<r:
            if s[l].lower() != s[r].lower():
                return isPalindrom(l+1,r) or isPalindrom(l,r-1)

            l+=1
            r-=1

        return True