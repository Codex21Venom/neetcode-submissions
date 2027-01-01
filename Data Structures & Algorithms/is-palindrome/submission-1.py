class Solution:
    def isPalindrome(self, s: str) -> bool:
        st=[]
        for i in s:
            if i.isalnum():
                st.append(i.lower())
        back=len(st)-1
        front=0
        while front<=back:
            if st[front]==st[back]:
                front+=1
                back-=1
            else:
                return False
        return True