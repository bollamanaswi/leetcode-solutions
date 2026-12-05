class Solution(object):
    def putMarbles(self, weights, k):
        n = len(weights)

        if k == 1:
            return 0

        arr = []

        for i in range(n - 1):
            arr.append(weights[i] + weights[i + 1])

        arr.sort()

        mini = 0
        maxi = 0

        for i in range(k - 1):
            mini += arr[i]
            maxi += arr[n - 2 - i]

        return maxi - mini
        