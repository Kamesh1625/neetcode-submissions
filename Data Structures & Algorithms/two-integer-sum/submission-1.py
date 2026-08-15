class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        for i,x in enumerate(nums):
            for j, y in enumerate(nums):
                if (i < len(nums) and j < len(nums)) and ( i != j):
                    if x + y == target:
                        output = [i, j]
                        return output
        