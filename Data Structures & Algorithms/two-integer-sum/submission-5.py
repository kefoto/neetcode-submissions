class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i, j, l = 0, len(nums) - 1, [(x, i) for i, x in enumerate(nums)]
        l.sort()
        
        while i < j:
            sum = l[i][0] + l[j][0]
            if sum == target:
                return [min(l[i][1], l[j][1]),max(l[i][1], l[j][1])]
            elif sum > target:
                j -= 1
            else:
                i += 1

        return []