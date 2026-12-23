class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:

        max = 0 

        numset = set(nums)

        for i in nums:

            current = 1
            
            j = i
            while j+1 in numset:
                current += 1 

                j += 1

                numset.remove(j)

            j = i
            while j-1 in numset:
                current += 1

                j -= 1

                numset.remove(j)

            if current > max:
                max = current 



        return max



            

            


            



        

                
                
                

        