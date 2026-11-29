# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:
        if not root:
            return ""
        ans = []
        queue = deque()
        queue.append(root)
        ans.append(str(root.val))
        while queue:
            size = len(queue)
            for i in range(size):
                x = queue.popleft()
                if x.left:
                    queue.append(x.left)
                    ans.append(str(x.left.val))
                else:
                    ans.append("a")
                if x.right:
                    queue.append(x.right)
                    ans.append(str(x.right.val))
                else:
                    ans.append("a")
        return ",".join(ans)

    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        if data == "":
            return None
        newData = data.split(",")
        root = TreeNode(int(newData[0]))
        i = 0
        queue = deque()
        queue.append(root)
        while queue:
            size = len(queue)
            for _ in range(size):
                x = queue.popleft()
                i += 1
                x.left = None if i >= len(newData) or newData[i] == "a" else TreeNode(newData[i])
                if x.left:
                    queue.append(x.left)
                i += 1
                x.right = None if i >= len(newData) or newData[i] == "a" else TreeNode(newData[i])
                if x.right:
                    queue.append(x.right)
        return root

