class Solution:
    def isPalindrome(self, s: str) -> bool:
        #to conver upper case lettter to lowercase use .lower()
        #clean_text = "".join(char for char in text if char.isalnum() or char == " ")
        
        left = 0
        

        #result = []
        clean_text = "".join(char for char in s if char.isalnum())
        x = clean_text.lower()
        right = len(x) - 1


        while left < right:
            if x[left] != x[right]:
                return False
            left += 1
            right -= 1

        return True
        
