class ListNode:
    def __init__(self, key=0, val=0, prev=None, next=None):
        self.key = key
        self.val = val
        self.use = 1
        self.prev = prev
        self.next = next
class LFUCache:

    def __init__(self, capacity: int):
        self.keyToNode = defaultdict(ListNode)
        self.useToLRU = defaultdict(tuple)
        self.size = 0
        self.capacity = capacity
        self.minUse = 1

    def get(self, key: int) -> int:
        if key not in self.keyToNode:
            return -1
        node = self.keyToNode[key]
        # remove node from current use
        head1, tail1 = self.useToLRU[node.use]
        if not node.next and not node.prev:
            self.useToLRU.pop(node.use)
            self.minUse = self.minUse+1 if self.minUse == node.use else self.minUse
        elif not node.next:
            node.prev.next = None
            self.useToLRU[node.use] = (head1, node.prev)
        elif not node.prev:
            node.next.prev = None
            self.useToLRU[node.use] = (node.next, tail1)
        else:
            node.prev.next = node.next
            node.next.prev = node.prev
        # put node in head of new use
        node.prev, node.next = None, None
        if node.use + 1 not in self.useToLRU:
            self.useToLRU[node.use + 1] = (node, node)
        else:
            head2, tail2 = self.useToLRU[node.use + 1]
            node.next = head2
            head2.prev = node
            self.useToLRU[node.use + 1] = (node, tail2)
        node.use += 1
        return node.val

    def put(self, key: int, value: int) -> None:
        if key in self.keyToNode:
            self.keyToNode[key].val = value
            _ = self.get(key)
        else:
            if self.size == self.capacity:
                head1, tail1 = self.useToLRU[self.minUse]
                if head1 == tail1:
                    self.keyToNode.pop(head1.key)
                    self.useToLRU.pop(self.minUse)
                else:
                    node = tail1
                    tail1 = tail1.prev
                    tail1.next = None
                    self.useToLRU[self.minUse] = (head1, tail1)
                    self.keyToNode.pop(node.key)
            else:
                self.size += 1
            # put in the new (key, val) mapping
            node = ListNode(key, value)
            self.keyToNode[key] = node
            if 1 not in self.useToLRU:
                self.useToLRU[1] = (node, node)
            else:
                head2, tail2 = self.useToLRU[1]
                node.next = head2
                head2.prev = node
                self.useToLRU[1] = (node, tail2)
            self.minUse = 1

    
        

# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)