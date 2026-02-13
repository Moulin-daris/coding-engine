class Solution(object):
    def mergeAlternately(self, word1, word2):
        """
        Merge two strings by alternating characters starting from word1.
        If one string is longer, append the remaining characters at the end.
        
        :type word1: str
        :type word2: str
        :rtype: str
        """
        merged = []
        min_length = min(len(word1), len(word2))
        for i in range(min_length):
            merged.append(word1[i])
            merged.append(word2[i])
        if len(word1) > min_length:
            merged.append(word1[min_length:])
        elif len(word2) > min_length:
            merged.append(word2[min_length:])
        
        return "".join(merged)
