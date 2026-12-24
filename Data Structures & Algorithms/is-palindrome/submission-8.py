class Solution:
    def isPalindrome(self, s: str) -> bool:

        s = s.replace(" ","")


        s = list(s)

        j = s[::-1]

        print(j)

      

        i = 0
        k = 0



        while i < len(s) and k < len(j):
            print(s[i])

        
            while  i < len(s) and not s[i].isalnum():
                
                i += 1

            while k < len(j) and not j[k].isalnum():
                k += 1
            
            if i >= len(s) or k >= len(j):
                break

            if s[i].isalpha() and j[k].isalpha():    

                if s[i].lower() != j[k].lower():
                    return False

            elif s[i] != j[k]:
                return False

            
            i += 1

            k += 1
            
        return True 

        






      
            

      



        ### while i< len(s):
        # if s[i] != s[len(s)-i-1]:
        #    return False


        # return True



                

        
        
                


            





        