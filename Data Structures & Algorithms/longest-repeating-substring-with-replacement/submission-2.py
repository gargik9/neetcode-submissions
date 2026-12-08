class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        max_length = 0
        hashmap = {}
        maxf = 0
        frequency = 0
        l = 0

        for r in range(len(s)):

            hashmap[s[r]] = hashmap.get(s[r],0)+1
            frequency = hashmap.get(s[r])

            maxf = max(frequency, maxf)

            while (r-l+1)-maxf>k:
                hashmap[s[l]]-=1
                l+=1

            max_length = max((r-l+1), max_length)

        return max_length

        

