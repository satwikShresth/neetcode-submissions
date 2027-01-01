
def palindrome(s,l,r):
    while l<r:
        if s[l] != s[r]:
            return False, (l,r)

        l += 1
        r -= 1

    return True, (l,r)
class Solution:
    def validPalindrome(self, s: str) -> bool:
        l,r=0,len(s)-1

        bl,pt= palindrome(s,l,r)

        if not bl:
            l, r = pt
            bl, _ = palindrome(s,l+1,r)
            if not bl:
                bl, _ = palindrome(s,l,r-1)

        return bl