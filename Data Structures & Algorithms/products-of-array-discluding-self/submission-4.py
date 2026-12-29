class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = []
        nonzero_product, zero_count = 1, 0
        
        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                nonzero_product *= num
        
        for num in nums:
            if (num != 0 and zero_count > 0) or (num == 0 and zero_count > 1):
                result.append(0)
                continue
            elif num == 0 and zero_count == 1:
                result.append(nonzero_product)
                continue
            result.append(nonzero_product // num)

        return result