class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        i = 0
        j = len(nums)-1
        prefix_products = []
        suffix_products = []
        result = []
    
        for _ in range(len(nums)):
            if i == 0:
                prefix_products.append(nums[i])
                suffix_products.append(nums[j])
            else:
                prefix_products.append(nums[i] * prefix_products[i-1])
                suffix_products.append(nums[j] * suffix_products[i-1])
            i += 1
            j -= 1
    
        suffix_products.reverse()
    
        for i in range(len(nums)):
            if i == 0:
                result.append(suffix_products[i+1])
                continue
    
            if i == len(nums)-1:
                result.append(prefix_products[i-1])
                continue
    
            result.append(prefix_products[i-1] * suffix_products[i+1])        
        
        return result