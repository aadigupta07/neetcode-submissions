class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        lists = defaultdict(list)

        for string in strs:
            key = "".join(sorted(string))

            lists[key].append(string)
        
        return list(lists.values())