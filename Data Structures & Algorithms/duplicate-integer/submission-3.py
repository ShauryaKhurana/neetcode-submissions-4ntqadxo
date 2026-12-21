
from collections import defaultdict
class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        hash = defaultdict(int)


        for num in nums:
            hash[num]+=1

            if hash[num]>1:
                return True

        return False
    
                




            


        