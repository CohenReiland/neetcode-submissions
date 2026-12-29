class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        seen = {} # sorted string, array of strings that relate

        for string in strs:
            sorted_string =  "".join((sorted(string)))
            if sorted_string not in seen:
                seen[sorted_string] = [string]
            else:
                seen[sorted_string].append(string)
        return list(seen.values())
