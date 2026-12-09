class Node:
    def __init__(self, val, key):
        self.val = val
        self.key = key

        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity

        self.hash_map = {}

        # key -> Node()
        self.head = Node(0, 0)
        self.tail = Node(0,0)
        
        self.head.next = self.tail
        self.tail.prev = self.head

    def remove(self, node):

        node.next.prev = node.prev
        node.prev.next = node.next

    def insert(self, node):
        self.tail.prev.next = node
        node.prev = self.tail.prev
        node.next = self.tail
        self.tail.prev = node


    def get(self, key: int) -> int:
        if key not in self.hash_map:
            return -1
        
        # return the hashed value
        # remove its current postion, and insert
        node = self.hash_map[key]
        self.remove(node)
        self.insert(node)
        return node.val

    def put(self, key: int, value: int) -> None:
        # check if its in the cache
        if key in self.hash_map:
            node_to_update = self.hash_map[key]
            node_to_update.val = value
            self.remove(node_to_update)
            self.insert(node_to_update)
        # if its not, 
        else:
            new_node = Node(value,key)
            # if not within capacity
            if len(self.hash_map) >= self.capacity:
                val_to_clear = self.head.next.key
                self.remove(self.head.next)
                del self.hash_map[val_to_clear]

            self.insert(new_node)
            self.hash_map[key] = new_node
            


