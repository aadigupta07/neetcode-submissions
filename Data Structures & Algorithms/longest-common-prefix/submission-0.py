class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        count = 0
        for i in range(len(strs[0])):
            c = strs[0][i] #ith index letter of first word
            for j in range(len(strs)):
                if i >= len(strs[j]) or strs[j][i] != c:
                    return strs[0][:count]
            
            count+=1
        
        if count == 0:
            return ""