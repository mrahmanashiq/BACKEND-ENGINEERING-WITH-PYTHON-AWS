def two_sum(nums: list[int], target: int) -> list[int]:
    for i in range (0, len(nums)):
        hold = nums[i]
        for j in range(i+1, len(nums)):
            if hold + nums[j] == target:
                return [i, j]

    return None

def two_sum_optimized(nums: list[int], target: int) -> list[int]:
    visited = {}
    for i in range(len(nums)):
        rem = target - nums[i]
        if (rem in visited):
            return [i, visited[rem]]

        visited[nums[i]] = i

    return None


if __name__ == "__main__":
    nums = [3, 7, 11, 15]
    target = 9
    result = two_sum(nums, target)

    if (result):
        print(result)

# two_sum -> time complexity O(n^2) space complexity O(1)
# two_sum_optimized -> time complexity O(n) space complexity O(n)