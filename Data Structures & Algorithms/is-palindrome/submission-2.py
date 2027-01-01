class Solution:
    def isPalindrome(self, s: str) -> bool:
        back=len(s)-1
        front=0
        while front<back:
            if s[front].isalnum() and s[back].isalnum():
                if s[front].lower()==s[back].lower(): 
                    front+=1
                    back-=1
                else:
                    return False
            if not s[front].isalnum():
                front+=1
            if not s[back].isalnum():
                back-=1
        return True