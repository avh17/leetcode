# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def delNodes(self, root: Optional[TreeNode], to_delete: List[int]) -> List[TreeNode]:
        forest = []
        delete_set = set(to_delete)

        def dfs(node):
            if not node:
                return None

            node.left = dfs(node.left)
            node.right = dfs(node.right)

            if node.val in delete_set:
                if node.left:
                    forest.append(node.left)


                if node.right:
                    forest.append(node.right)

                return None

            return node

        root = dfs(root)
        if root!=None:
            forest.append(root)

        return forest

        
        # time 0(K+N)