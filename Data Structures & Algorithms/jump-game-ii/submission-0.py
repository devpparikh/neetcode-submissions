class Solution:
    def jump(self, nums: List[int]) -> int:
        reach, curr_end = 0, 0
        jumps = 0

        for i, num in enumerate(nums[:-1]):
            reach = max(reach, i+num)

            if i==curr_end:
                jumps+=1
                curr_end = reach

        return jumps