class Doubly:
    def __init__(self,val,next,prev):
        self.val,self.next,self.prev=val,next,prev

class MyCircularQueue:

    def __init__(self, k: int):
        self.space=k
        self.left=Doubly(0,None,None)
        self.right=Doubly(0,None,self.left)
        self.left.next=self.right

    def enQueue(self, value: int) -> bool:
        if not self.isFull():
            curr=Doubly(value,self.right,self.right.prev)
            self.right.prev.next=curr
            self.right.prev=curr
            self.space-=1
            return True
        return False

    def deQueue(self) -> bool:
        if not self.isEmpty():
            self.left.next=self.left.next.next
            self.left.next.prev=self.left
            self.space+=1
            return True
        return False

    def Front(self) -> int:
        if not self.isEmpty():
            return self.left.next.val
        return -1

    def Rear(self) -> int:
        if not self.isEmpty():
            return self.right.prev.val
        return -1

    def isEmpty(self) -> bool:
        if self.left.next==self.right: return True 
        return False

    def isFull(self) -> bool:
        if self.space==0: return True 
        return False
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()