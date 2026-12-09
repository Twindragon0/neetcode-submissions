class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class MyCircularQueue:

    def __init__(self, k: int):
        self.arr = [0] * k
        self.front = 0
        self.back = 0
        self.empty = True
        self.k = k

    def enQueue(self, value: int) -> bool:
        if self.isFull():
            return False
        if self.isEmpty():
            self.arr[self.back] = value
            self.empty = False
        else:
            self.back = (self.back + 1) % self.k
            self.arr[self.back] = value
        return True

    def deQueue(self) -> bool:
        if self.isEmpty():
            return False
        if self.front == self.back:
            self.empty = True
        else:
            self.front = (self.front + 1) % self.k
        return True

    def Front(self) -> int:
        return self.arr[self.front] if not self.isEmpty() else -1
        
    def Rear(self) -> int:
        return self.arr[self.back] if not self.isEmpty() else -1

    def isEmpty(self) -> bool:
        return self.empty

    def isFull(self) -> bool:
        return not self.isEmpty() and (self.back + 1) % self.k == self.front
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()