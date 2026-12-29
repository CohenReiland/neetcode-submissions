class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_feq = Counter(nums)
        result = []

        bucket_array = [[] for _ in range(len(nums) + 1)]

        for num in num_feq:
            bucket_array[num_feq[num]].append(num)

        for i in range(len(bucket_array) - 1, 0, -1):
            while len(bucket_array[i]) > 0 and k > 0:
                result.append(bucket_array[i].pop())
                k -= 1
        return result