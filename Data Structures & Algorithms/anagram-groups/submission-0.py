class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        l = dict()
        k = list()
        for i in strs:
            x = [0]*26
            for j in i:
                x[97-ord(j)]+=1
            z = tuple(x)
            if z in l:
                l[z].append(i)
            else:
                l[z]= [i]
        
        for i in l:
            k.append(l[i])
        
        return k


        