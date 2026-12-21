from collections import defaultdict 


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        ss = defaultdict(int)
        tt = defaultdict(int)

        for c1 in s:
            ss[c1]+=1

        for c2 in t:
            
            tt[c2]+=1

        if ss == tt: 
            return True 
        
        else: 
            return False
            

        





        


    