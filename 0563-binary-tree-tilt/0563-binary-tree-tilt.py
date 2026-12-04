class Solution(object):
    def findTilt(self, root):
        ans = [0]

        def total(root):
            if root is None:
                return 0

            left = total(root.left)
            right = total(root.right)

            ans[0] += abs(left - right)

            return root.val + left + right

        total(root)
        return ans[0]
        