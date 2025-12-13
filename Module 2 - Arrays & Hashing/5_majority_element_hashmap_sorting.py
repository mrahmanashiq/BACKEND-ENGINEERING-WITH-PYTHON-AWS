def majority_element_sorting(nums: list[int]) -> int:
    nums.sort()
    mid = int(len(nums) / 2)
    return nums[mid]

if __name__ == "__main__":
    nums = [2,2,1,1,1,2,2]
    print(majority_element_sorting(nums))

# tc: O(n log n)