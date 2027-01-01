class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        dici = {}
        result = []
        for num in nums:
            if num in dici:
                dici[num] += 1
            else:
                dici[num] = 1
        for num in dici:
            if dici[num] > (len(nums)/3):
                result.append(num)
        return result

        