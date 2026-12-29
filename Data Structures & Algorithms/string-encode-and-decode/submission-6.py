class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""

        for word in strs:
            encoded_string += str(len(word)) + "#" + word
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_strings, index = [], 0

        while index < len(s):
            j = index
            while s[j] != "#":
                j += 1    
            length = int(s[index : j])
            decoded_strings.append(s[j + 1 : j + 1 + length])
            index = j + 1 + length
        return decoded_strings
