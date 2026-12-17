class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        group = {}

        for string in strs :
            count = [0]*26
            for char in string: 
                count[ord(char)-ord('a')] +=1
            key = tuple(count)

            if key not in group: 
                group[key] = []

            group[key].append(string)

        ans = list(group.values())

        return ans