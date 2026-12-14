class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        found = False
        for num in nums:
            if not found:
                if num == 0:
                    found = True
                    continue
            product *= num

        result = [product] * len(nums)
        for i in range(len(result)):
            if found: 
                if nums[i] != 0:
                    result[i] = 0
            else:
                result[i] = int(result[i]/nums[i])

        return result
