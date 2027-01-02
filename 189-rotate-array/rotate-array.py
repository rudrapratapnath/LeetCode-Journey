class Solution:
    def rotate(self, nums: list[int], k: int) -> None:

        k = k % len(nums)

        if k == 0:
            return

        first = nums[:-k]
        last = nums[-k:]

        nums[:] = last + first