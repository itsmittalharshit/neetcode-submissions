class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        z = dict()
        x = []
        for i in range(len(nums)):
            if target - nums[i] in z:
                x.append(z[target - nums[i]])
                x.append(i)
                return x
            a = nums[i]
            z[a] = i
        return False
            

