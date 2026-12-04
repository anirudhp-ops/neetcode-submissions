class Solution:
    def longestPalindrome(self, s: str) -> str:

        if len(s) == 1: 
            return s 

        res = 1

        res_idx = 0 

        for i in range(len(s)): 

            left = i
            right = i

            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > res: 
                    res = right - left + 1 
                    res_idx = left
                
                left -= 1 
                right += 1 


            left = i 
            right = i+1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left + 1 > res: 
                    res = right - left + 1 
                    res_idx = left
                
                left -= 1 
                right += 1 
        
        return s[res_idx: res_idx + res]
            

