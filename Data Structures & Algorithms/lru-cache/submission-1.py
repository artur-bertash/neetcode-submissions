class Node:
    def __init__(self, key=0, val=0):
        self.prev = None
        self.next = None 
        self.key = key 
        self.val = val
class LRUCache:

    def __init__(self, capacity: int):
        self.mp = {}
        self.capacity = capacity
        self.left, self.right = Node(), Node()
        self.left.next = self.right
        self.right.prev = self.left
    def insert(self, node):
        node.next = self.left.next
        self.left.next.prev = node
        self.left.next = node
        node.prev = self.left
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    def get(self, key: int) -> int:
        if key in self.mp:
            self.remove(self.mp[key])
            self.insert(self.mp[key])
            return self.mp[key].val
        return -1
            

    def put(self, key: int, value: int) -> None:
        if key in self.mp:
            self.remove(self.mp[key])
            self.mp[key].val = value
            self.insert(self.mp[key])
            return
        self.mp[key] = Node(key, value)
        self.insert(self.mp[key])
        if len(self.mp) > self.capacity:
            to_delete = self.right.prev 
            self.remove(to_delete)
            del self.mp[to_delete.key]
        

