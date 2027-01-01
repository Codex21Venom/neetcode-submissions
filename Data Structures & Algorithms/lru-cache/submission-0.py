class Node:
    def __init__(self,key=0,val=0,next=None,prev=None):
        self.key,self.val,self.next,self.prev=key,val,next,prev

class LRUCache:

    def __init__(self, capacity: int):
        self.cap=capacity
        self.cache={}
        self.left=Node()
        self.right=Node(0,0,None,self.left)
        self.left.next=self.right

    def remove(self,node): #remove node at any point
        node.prev.next, node.next.prev = node.next, node.prev

    def insert(self,node): #insert node at right
        node.next, node.prev, self.right.prev.next, self.right.prev = self.right, self.right.prev, node, node

    def get(self, key: int) -> int: 
    #reposition the associated node with that key to the right side as RIGHT=MOST RECENTLY USED AND LEFT=LEAST RECENTLY USED
        if key in self.cache:
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            return self.cache[key].val
        return -1
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key]=Node(key,value)
        self.insert(self.cache[key])

        if len(self.cache)>self.cap:
            lru=self.left.next
            self.remove(lru)
            del self.cache[lru.key]