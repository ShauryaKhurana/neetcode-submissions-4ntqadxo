class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:



        hash={}
        for z in enumerate(nums):
            hash[z[1]]=z[0]
        i=0
        while i < len(nums):
            dif = target - nums[i]

            

            if dif in hash and hash[dif]!=i:
                return ([i,hash[dif]])
            i+=1



        