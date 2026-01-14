class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        
        # Dict for fast lookup: key → Node reference
        self.cache = {}
        
        # Dummy nodes that mark the ends of our linked list
        self.head = Node(0,0)
        self.tail = Node(0,0)
        
        # Connect dummy Nodes
        self.head.next = self.tail
        self.tail.prev = self.head
        
    def _add_to_tail(self, node):
        old_last = self.tail.prev
        
        # Set new node pointers
        node.next = self.tail
        node.prev = self.tail.prev
        
        # Update existing nodes to point to new node
        old_last.next = node
        self.tail.prev = node
        
    def _remove(self, node):
        # Remove node by connecting neighbors
        node.prev.next = node.next
        node.next.prev = node.prev
        
        
    def get(self, key):
        # If key does not exist, return -1
        if key not in self.cache:
            return -1
        else:
            # Get the node
            node = self.cache[key]
            print("Retrieved {0}".format(node))
            
            # Set as most recent node
            self._remove(node)
            self._add_to_tail(node)
            
            return node.value
        
        
    def put(self, key, value):
        # Case 1: Key already exists - update and move to tail
        if key in self.cache:
            node = self.cache[key]
            # Update the value
            node.value = value
            self._remove(node)
            self._add_to_tail(node)
            print("Value exists, updated and market as recent")
            
        # Case 2: Cache is full - evict least recent, then add new
        elif len(self.cache) >= self.capacity:
            # Evict the node right after head
            lru_node = self.head.next
            # Remove from cache dict
            self._remove(lru_node)
            del self.cache[lru_node.key]
            print("Evicted least recent member")
            
            # Add new node
            new_node = Node(key, value)
            self.cache[key] = new_node
            self._add_to_tail(new_node)
            print("Added new member")
            
        # Case 3: Cahe not full - just add 
        else:
            new_node = Node(key, value)
            self.cache[key] = new_node
            self._add_to_tail(new_node)
            print("Added new member")
 
class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None
        self.prev = None
        
    def __repr__(self):
        return f"Node({self.key}: {self.value})"
        
myLRU = LRUCache(3)

myLRU.put("item1", 1)
myLRU.put("item2", 2)
myLRU.put("item3", 3)

print(myLRU.cache)

print("Acessing 'item1'")
myLRU.get("item1")

myLRU.put("item4", 4)

print(myLRU.cache)
