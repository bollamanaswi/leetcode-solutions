class Solution(object):
    def findPairs(self, nums, k):
        count = 0
        seen = set()
        pairs = set()

        for i in nums:
            if i - k in seen:
                pairs.add(i - k)

            if i + k in seen:
                pairs.add(i)

            seen.add(i)

        return len(pairs)
        