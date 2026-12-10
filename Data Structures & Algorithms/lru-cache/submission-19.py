class ListNode:
    def __init__(self, key=0, val=0, next=None, prev=None):
        self.key = key
        self.val = val
        self.next = next
        self.prev = prev
class LRUCache:

    def __init__(self, capacity: int):
        self.size = 0
        self.keyToNode = defaultdict(ListNode)
        self.head, self.tail = None, None # head = most recently used
        self.capacity = capacity

    def get(self, key: int) -> int:
        return self.moveToFront(key)

    def put(self, key: int, value: int) -> None:
        if key not in self.keyToNode:
            self.size += 1
            if self.size > self.capacity:
                self.keyToNode.pop(self.tail.key)
                if not self.tail.prev:
                    self.head = self.tail = None
                else:
                    self.tail = self.tail.prev
                    self.tail.next = None
                self.size -= 1
            newNode = ListNode(key, value)
            self.keyToNode[key] = newNode
            if not self.head:
                self.head = self.tail = newNode
            else:
                self.head.prev = newNode
                newNode.next = self.head
                self.head = newNode
        else:
            self.keyToNode[key].val = value
            _ = self.moveToFront(key)

    def moveToFront(self, key):
        if key not in self.keyToNode:
            return -1
        node = self.keyToNode[key]
        if self.head != node: # move to least recently used
            self.tail = node.prev if node == self.tail else self.tail
            node.prev.next = node.next
            if node.next:
                node.next.prev = node.prev
            node.prev = None
            node.next = self.head
            self.head.prev = node
            self.head = node
        return node.val
        



        
        
        
