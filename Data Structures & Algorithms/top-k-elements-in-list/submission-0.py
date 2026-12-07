class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for num in nums:
            if num in freq:
                freq[num] += 1
            else:
                freq[num] = 1
        
        top = []
        for _ in range(k):
            max = 0
            key = 0
            for k, v in freq.items():
                if v > max:
                   max = v
                   key = k 
            freq.pop(key)
            top.append(key)
        return top