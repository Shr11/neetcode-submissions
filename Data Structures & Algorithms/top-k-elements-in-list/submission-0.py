class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ans = []
        freq_map = {}

        # frequency counter 
        for no in nums : 
            if no not in freq_map:
                freq_map[no] = 0
            freq_map[no] += 1

        # we create buckets of frequencies
        buckets = [[] for _ in range(len(nums) +1)]

        # putting each no in its freq bucket
        for no, freq in freq_map.items():
            # buckets[freq] = no
            buckets[freq].append(no)

        # getting top k freq elements in ans
        for freq in range(len(nums),0,-1):
            # unpack the numbers in this frequency bucket 
            for no in buckets[freq]:
                ans.append(no)

                # if k items up, return
                if len(ans) == k:
                    return ans