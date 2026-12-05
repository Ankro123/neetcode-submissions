class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp = dict()

        for i, n in enumerate(nums):
            c = target - n
            if c in temp:
                return [temp[c], i]

            temp[n] = i
        
        return []