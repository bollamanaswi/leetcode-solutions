class Solution(object):
    def maximumUnits(self, boxTypes, truckSize):
        boxTypes.sort(key=lambda x: x[1], reverse=True)

        ans = 0

        for boxes, units in boxTypes:
            take = min(boxes, truckSize)

            ans += take * units
            truckSize -= take

            if truckSize == 0:
                break

        return ans
        