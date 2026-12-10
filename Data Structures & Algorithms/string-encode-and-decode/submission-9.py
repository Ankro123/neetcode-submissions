class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs:
            encoded = "&12&".join(strs)
        else:
            encoded = 'NULL'    
        return encoded

    def decode(self, s: str) -> List[str]:
        if s == 'NULL':
            return []
        decoded = s.split("&12&")
        print(decoded)
        if decoded:
            return decoded
        else:
            return ['']