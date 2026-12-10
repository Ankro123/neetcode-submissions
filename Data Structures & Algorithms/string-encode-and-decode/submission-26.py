class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_list = []
        for s in strs:
            l = str(len(s))
            encoded_list.append(l+'#'+s)
        encoded = ''.join(encoded_list)
        return encoded

    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        print(s)
        decoded = []
        temp_list = []
        i = 0
        # temp_length = []
        # while s[i] != '#':
        #     temp_length.append(s[i])
        #     i+=1
        l = 0
        print(l)
        while i < len(s):
            if l <= 0:
                if i != 0:
                    decoded.append(''.join(temp_list))
                temp_list = []
                temp_length = []
                while s[i] != '#':
                    print(s[i])
                    temp_length.append(str(s[i]))
                    i+=1
                l = int(''.join(temp_length))
                i+=1
    
            if i >= len(s):
                break
            if l <= 0:
                continue
            temp_list.append(s[i])
            i += 1
            l -= 1
        decoded.append(''.join(temp_list))
        return decoded