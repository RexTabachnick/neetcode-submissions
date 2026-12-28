class Solution:
    def isPalindrome(self, s: str) -> bool:
        # odd palindrome
        pal = "".join([st for st in s if st.isalnum()]).lower()

        if len(pal) == 0 or len(pal) == 1:
            return True
        
        if len(pal) % 2 != 0:
            mid = len(pal) // 2
            left = mid-1
            right = mid+1
            while left>=0 and right<len(pal):
                if pal[left] != pal[right]:
                    return False
                left -= 1
                right += 1
        
        else:
            left = len(pal) // 2 - 1
            right = left + 1
            while left>=0 and right<len(pal):
                if pal[left] != pal[right]:
                    return False
                left -= 1
                right += 1

        
        return True