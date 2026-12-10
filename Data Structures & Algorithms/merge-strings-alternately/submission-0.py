class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        sol = []

        i = 0

        while i < len(word1) and i < len(word2):
            sol.append(word1[i])
            sol.append(word2[i])
            i += 1
        
        while i < len(word1):
            sol.append(word1[i])
            i += 1
        
        while i < len(word2):
            sol.append(word2[i])
            i += 1
        
        return "".join(sol)