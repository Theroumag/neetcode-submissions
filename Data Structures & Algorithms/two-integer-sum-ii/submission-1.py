class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        front = 0
        back = len(numbers) - 1

        total = numbers[front] + numbers[back]
        while total != target:
            if total > target:
                back -= 1
            else:
                front += 1
            total = numbers[front] + numbers[back]

        return [front+1, back+1]

        