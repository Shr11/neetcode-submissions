class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        ans = []
        for i in range(len(nums)): 
            m = 1
            j = 0
            while(j < len(nums)):
                if j == len(nums)-1:
                    if j == i :
                        break

                elif j == i:
                    j+=1
                    
                m *= nums[j]
                
                j+=1

            ans.append(m)

        return ans