class Solution:
    def arrayChange(self, nums, operations):
        mp = {}

        for i in range(len(nums)):
            mp[nums[i]] = i

        for op in operations:
            old = op[0]
            new = op[1]

            idx = mp[old]
            nums[idx] = new

            del mp[old]
            mp[new] = idx

        return nums