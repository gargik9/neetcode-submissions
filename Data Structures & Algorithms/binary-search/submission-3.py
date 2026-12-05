class Solution:
    def search(self, nums: List[int], target: int) -> int:
        

        left = 0
        right = len(nums)-1
        ans = -1

        for i in range(len(nums)):

            mid = left+(right-left)//2

            if target<nums[mid]:

                right = mid-1

            elif target>nums[mid]:

                left = mid+1

            else:

                ans = mid

        return ans
            

