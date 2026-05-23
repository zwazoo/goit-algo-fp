"""Visualize DFS and BFS traversals of a heap-based binary tree using node colors."""

import heapq
from collections import deque

from task4 import build_heap_tree, draw_tree

def reset_colors(root):
    if root is None:
        return

    stack = [root]

    while stack:
        node = stack.pop()
        node.color = "skyblue"

        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)

def generate_color(step, total_steps):
    ratio = step / max(total_steps - 1, 1)

    r = int(18 + 180 * ratio)
    g = int(60 + 150 * ratio)
    b = int(120 + 100 * ratio)

    return f"#{r:02x}{g:02x}{b:02x}"

def dfs_visualize(root, total_steps):
    visited = set()
    stack = [root]
    step = 0

    while stack:
        node = stack.pop()
        if node and node.id not in visited:
            visited.add(node.id)
            node.color = generate_color(step, total_steps)
            step += 1

            # Add right child first so that left child is processed first (LIFO order).
            stack.append(node.right)
            stack.append(node.left)

def bfs_visualize(root, total_steps):
    visited = set()
    queue = deque([root])
    step = 0

    while queue:
        node = queue.popleft()
        
        if node and node.id not in visited:
            visited.add(node.id)
            node.color = generate_color(step, total_steps)
            step += 1

            queue.append(node.left)
            queue.append(node.right)

def count_nodes(node):
    if node is None:
        return 0
    
    return 1 + count_nodes(node.left) + count_nodes(node.right)

if __name__ == "__main__":
    heap_list = [5, 3, 8, 1, 4, 7, 9, 2, 6, 0, 10]

    heapq.heapify(heap_list)
    heap_tree_root = build_heap_tree(heap_list)

    total_steps = count_nodes(heap_tree_root)

    # Visualize the heap as a binary tree with DFS coloring.
    reset_colors(heap_tree_root)
    dfs_visualize(heap_tree_root, total_steps)
    draw_tree(heap_tree_root)

    # Visualize the heap as a binary tree with BFS coloring.
    reset_colors(heap_tree_root)
    bfs_visualize(heap_tree_root, total_steps)
    draw_tree(heap_tree_root)
