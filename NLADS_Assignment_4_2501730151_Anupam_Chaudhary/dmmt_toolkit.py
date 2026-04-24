# dmmt_toolkit.py
# Unit-4 Assignment: Data Management Mini Toolkit (DMMT)
# Author: Anupam Chaudhary (Roll No.: 2501730151)
# Course: Data Structures (ETCCDS202)
# ---------------------------------------------------------


# ===============================================================
# Task 1: Binary Search Tree (BST)
# ===============================================================

class BSTNode:
    def __init__(self, key):
        self.key   = key
        self.left  = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    # ---- Insert ----
    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return BSTNode(key)
        if key < node.key:
            node.left  = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        # equal keys are ignored (no duplicates)
        return node

    # ---- Search ----
    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return False
        if key == node.key:
            return True
        elif key < node.key:
            return self._search(node.left, key)
        else:
            return self._search(node.right, key)

    # ---- Delete ----
    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            print(f"  [Not Found] Key {key} not in BST.")
            return node
        if key < node.key:
            node.left  = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            # Case 1: Leaf node (no children)
            if node.left is None and node.right is None:
                return None
            # Case 2: One child
            elif node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            # Case 3: Two children — replace with inorder successor
            successor = self._min_node(node.right)
            node.key   = successor.key
            node.right = self._delete(node.right, successor.key)
        return node

    def _min_node(self, node):
        """Return node with smallest key in subtree."""
        while node.left is not None:
            node = node.left
        return node

    # ---- Inorder Traversal ----
    def inorder_traversal(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)


# ===============================================================
# Task 2: Graph (Adjacency List) + BFS + DFS
# ===============================================================

from collections import deque

class Graph:
    def __init__(self, directed=True):
        self.adj  = {}          # {node: [(neighbour, weight), ...]}
        self.directed = directed

    def add_node(self, node):
        if node not in self.adj:
            self.adj[node] = []

    def add_edge(self, u, v, weight=1):
        self.add_node(u)
        self.add_node(v)
        self.adj[u].append((v, weight))
        if not self.directed:
            self.adj[v].append((u, weight))

    def print_adjacency_list(self):
        print("  Adjacency List:")
        for node in sorted(self.adj):
            neighbours = ", ".join(f"{v}(w={w})" for v, w in self.adj[node])
            print(f"    {node} → [{neighbours}]")

    def bfs(self, start):
        """Breadth-First Search from start node."""
        visited = set()
        queue   = deque([start])
        visited.add(start)
        order   = []
        while queue:
            node = queue.popleft()
            order.append(node)
            for neighbour, _ in self.adj.get(node, []):
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append(neighbour)
        return order

    def dfs(self, start):
        """Depth-First Search from start node (recursive)."""
        visited = set()
        order   = []
        self._dfs_helper(start, visited, order)
        return order

    def _dfs_helper(self, node, visited, order):
        visited.add(node)
        order.append(node)
        for neighbour, _ in self.adj.get(node, []):
            if neighbour not in visited:
                self._dfs_helper(neighbour, visited, order)


# ===============================================================
# Task 3: Hash Table with Separate Chaining
# ===============================================================

class HashTable:
    """
    Hash table using separate chaining for collision resolution.
    Hash function: index = key % table_size
    Each bucket holds a list of (key, value) pairs.
    """

    def __init__(self, table_size=5):
        self.table_size = table_size
        self.table      = [[] for _ in range(table_size)]

    def _hash(self, key):
        return key % self.table_size

    def insert(self, key, value):
        idx    = self._hash(key)
        bucket = self.table[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)   # update existing
                return
        bucket.append((key, value))

    def get(self, key):
        idx    = self._hash(key)
        bucket = self.table[idx]
        for k, v in bucket:
            if k == key:
                return v
        return None   # key not found

    def delete(self, key):
        idx    = self._hash(key)
        bucket = self.table[idx]
        for i, (k, v) in enumerate(bucket):
            if k == key:
                bucket.pop(i)
                return True
        print(f"  [Not Found] Key {key} not in hash table.")
        return False

    def print_table(self):
        print(f"  Hash Table (size={self.table_size}):")
        for i, bucket in enumerate(self.table):
            print(f"    Bucket[{i}]: {bucket}")


# ===============================================================
# Main Runner
# ===============================================================

if __name__ == "__main__":

    print("╔══════════════════════════════════════════════════════════╗")
    print("║   Data Management Mini Toolkit (DMMT) — Unit 4          ║")
    print("║   Author: Anupam Chaudhary  |  Roll: 2501730151         ║")
    print("╚══════════════════════════════════════════════════════════╝")

    # ----------------------------------------------------------
    print("\n" + "="*60)
    print("Task 1: Binary Search Tree (BST)")
    print("="*60)

    bst = BST()
    keys = [50, 30, 70, 20, 40, 60, 80]
    print(f"\nInserting: {keys}")
    for k in keys:
        bst.insert(k)
    print(f"Inorder after insert: {bst.inorder_traversal()}")

    print("\n--- Search ---")
    for k in [20, 90]:
        found = bst.search(k)
        print(f"  search({k}): {'Found' if found else 'Not Found'}")

    print("\n--- Delete leaf node: 20 (no children) ---")
    bst.delete(20)
    print(f"  Inorder after deleting 20: {bst.inorder_traversal()}")

    print("\n--- Delete node with one child: insert 65, then delete 60 ---")
    bst.insert(65)
    print(f"  Inorder after inserting 65: {bst.inorder_traversal()}")
    bst.delete(60)
    print(f"  Inorder after deleting 60 (one child=65): {bst.inorder_traversal()}")

    print("\n--- Delete node with two children: delete 30 ---")
    bst.delete(30)
    print(f"  Inorder after deleting 30 (two children): {bst.inorder_traversal()}")

    print("\n--- Delete root node with two children: delete 50 ---")
    bst.delete(50)
    print(f"  Inorder after deleting 50 (root, two children): {bst.inorder_traversal()}")

    print("\n--- Edge case: delete non-existent key ---")
    bst.delete(999)

    # ----------------------------------------------------------
    print("\n" + "="*60)
    print("Task 2: Graph — Adjacency List + BFS + DFS")
    print("="*60)

    g = Graph(directed=True)
    edges = [
        ('A','B',2), ('A','C',4),
        ('B','D',7), ('B','E',3),
        ('C','E',1), ('C','F',8),
        ('D','F',5),
        ('E','D',2), ('E','F',6),
    ]
    for u, v, w in edges:
        g.add_edge(u, v, w)

    print()
    g.print_adjacency_list()

    bfs_order = g.bfs('A')
    print(f"\n  BFS from A: {' → '.join(bfs_order)}")

    dfs_order = g.dfs('A')
    print(f"  DFS from A: {' → '.join(dfs_order)}")

    print(f"\n  Total nodes: {len(g.adj)},  Total edges: {sum(len(v) for v in g.adj.values())}")

    # ----------------------------------------------------------
    print("\n" + "="*60)
    print("Task 3: Hash Table with Separate Chaining")
    print("="*60)

    ht = HashTable(table_size=5)
    insert_keys = [(10, 'ten'), (15, 'fifteen'), (20, 'twenty'), (7, 'seven'), (12, 'twelve')]
    print(f"\nInserting keys (table_size=5): {[k for k,v in insert_keys]}")
    print("  Hash function: index = key % 5")
    print("  Expected collisions:")
    for k, v in insert_keys:
        print(f"    key={k:2d}  →  bucket[{k%5}]")
        ht.insert(k, v)

    print()
    ht.print_table()

    print("\n--- Retrieve keys ---")
    for k in [10, 7, 12]:
        val = ht.get(k)
        print(f"  get({k:2d}): {val}")

    print("\n--- Delete key 15 from bucket[0] (collided bucket) ---")
    ht.delete(15)
    ht.print_table()

    print("\n--- Retrieve deleted key ---")
    val = ht.get(15)
    print(f"  get(15): {val if val else 'None (deleted)'}")

    print("\n--- Edge case: delete non-existent key ---")
    ht.delete(99)
