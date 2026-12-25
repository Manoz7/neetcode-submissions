# Two Pass
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        prevMap = {}

        for i, n in enumerate(nums):
            prevMap[n] = i

        for index, num in enumerate(nums):
            diff = target - num

            if diff in prevMap and prevMap[diff] != index:
                return [index, prevMap[diff]]

        return
        