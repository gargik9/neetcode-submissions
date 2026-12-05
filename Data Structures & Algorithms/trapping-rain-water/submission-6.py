class Solution:
    def trap(self, height: List[int]) -> int:
    
        left = 0
        right = len(height)-1
        max_heightl = height[left]
        max_heightr = height[right]
        area = 0

        while left<right:

            if max_heightl<=max_heightr:
                left+=1
                max_heightl = max(max_heightl, height[left])
                area+=max_heightl-height[left]

            else:
                right-=1
                max_heightr = max(max_heightr, height[right])
                area+=max_heightr-height[right]


        return area

