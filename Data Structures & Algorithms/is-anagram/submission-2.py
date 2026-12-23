class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        # Compare the lengths
        if len(s) != len(t):
            return False

        # Initialize HashMaps
        countS, countT = {}, {}

        # Run a loop for character count
        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        
        # Run a loop for comparison
        # for i in countS:
        #     if countS[i] != countT.get(i, 0):
        #         return False
            
        return countS == countT