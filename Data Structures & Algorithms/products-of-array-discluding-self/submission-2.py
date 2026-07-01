class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [0] * n
        postfix = [0] * n
        result = [0] * n

        # Prefix products
        for i in range(n):
            if i == 0:
                prefix[i] = nums[i]
            else:
                prefix[i] = nums[i] * prefix[i - 1]

        # Postfix products
        for i in range(n - 1, -1, -1):
            if i == n - 1:
                postfix[i] = nums[i]
            else:
                postfix[i] = nums[i] * postfix[i + 1]

        # Result
        for i in range(n):
            if i == 0:
                result[i] = postfix[i + 1]
            elif i == n - 1:
                result[i] = prefix[i - 1]
            else:
                result[i] = prefix[i - 1] * postfix[i + 1]

        return result