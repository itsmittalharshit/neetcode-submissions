class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        x, y = [0]*26, [0]*26
        for i in s:
            x[97 - ord(i)]+=1
        for i in t:
            if y[97 - ord(i)] >= x[97 - ord(i)]:
                return False
            y[97 - ord(i)]+=1
        
        if x == y:
            return True
        return False

        