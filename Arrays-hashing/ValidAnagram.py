# First solution Without Search
#leetcode = 15ms Beats 43.02%
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t) :
            return False
        j=len(s)-1
        
        if sorted(s) == sorted(t):
            return True
        else:
            return False

# Second solution after brainstorming and Search ( best in Memory beats 59.98 %)
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        count = {}

        for c in s:
            if c in count:
                count[c] += 1
            else:
                count[c] = 1

        for c in t:
            if c not in count:
                return False
            count[c] -= 1
            if count[c] < 0:
                return False

        return True