class Solution(object):

    def canCompleteCircuit(self, gas, cost):
        """
        :type gas: List[int]
        :type cost: List[int]
        :rtype: int
        """

        total = 0
        tank = 0
        start = 0

        for i in range(len(gas)):
            difference = gas[i] - cost[i]

            total += difference
            tank += difference

            # Cannot reach the next station
            if tank < 0:
                start = i + 1
                tank = 0

        if total >= 0:
            return start
        else:
            return -1