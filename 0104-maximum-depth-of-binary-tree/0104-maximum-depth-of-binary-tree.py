class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        # Recursive DFS
        return 1 + max(self.maxDepth(root.left),
                       self.maxDepth(root.right))


        # Iterative BFS (level-order)
        # level = 0
        # queue = deque([root]) # Double-Ended Queue
        # while queue:
        #     for i in range(len(queue)):
        #         node = queue.popleft()
        #         if node.left:
        #             queue.append(node.left)
        #         if node.right:
        #             queue.append(node.right)
        #     level += 1
        # return level


        # ------
        # Iterative DFS (pre-order)
        # stack = [[root, 1]]
        # res = 0
        # while stack:
        #     node, depth = stack.pop() # LIFO
        #     if node: # manage null
        #         res = max(res, depth)
        #         stack.append([node.left, depth + 1])
        #         stack.append([node.right, depth + 1])
        # return res

# TC: O(n)
# SC: O(h) <- balanced BT, O(n) worst case