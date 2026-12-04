class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        temp = []
        for str in strs:
            temp.append(''.join(sorted(str)))


        grouped_indices = {}
        for i, str in enumerate(temp):
            if str not in grouped_indices:
                grouped_indices[str] = []

            grouped_indices[str].append(i)

        grouped = []

        for v in grouped_indices.values():
            group = []
            for index in v:
                group.append(strs[index])
            grouped.append(group)
        
        return grouped
        
