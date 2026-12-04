class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        complement = 0
        hashmap = {}
        res = []

        for i in range(len(nums)):

            complement = target - nums[i]

            if nums[i] in hashmap:

                res.append(hashmap.get(nums[i]))
                res.append(i)

            hashmap[complement] = i

        return res
