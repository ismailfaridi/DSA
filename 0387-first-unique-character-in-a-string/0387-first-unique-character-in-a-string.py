class Solution:
    def firstUniqChar(self, s: str) -> int:
        # hashmap = {}
        # for ch in s:
        #     if ch in hashmap:
        #         hashmap[ch] += 1
        #     else:
        #         hashmap[ch] = 1

        hashmap = Counter(s)
        
        for idx, ch in enumerate(s):
            if hashmap[ch] == 1:
                return idx
        
        return -1

# Count the frequency of each character in a hashmap, then scan the string again in order and return the first index whose character has frequency 1. If none exist, return -1.
# TC: O(N)
# SC: O(N)