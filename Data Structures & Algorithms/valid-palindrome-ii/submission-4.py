class Solution:
    def validPalindrome(self, s: str) -> bool:
        n = len(s) 
        def is_pal(i,j):
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            return True

        i, j = 0, n-1
        while i < j:
            if s[i] != s[j]:
                a = s[i:j]
                b = s[i+1:j+1]
                return is_pal(i,j-1) or is_pal(i+1,j)
            else:
                i += 1
                j -= 1
        return True


        # found = 0
        # while i < j:       
        #     if s[i] != s[j] and found == 1:
        #         return False
        #     elif s[i] != s[j] and found == 0: #只计数，没有移除那个元素继续比较
        #         found = 1
        #         i += 1
        #         j -= 1
        #     else:
        #         i += 1
        #         j -= 1

        # return True
