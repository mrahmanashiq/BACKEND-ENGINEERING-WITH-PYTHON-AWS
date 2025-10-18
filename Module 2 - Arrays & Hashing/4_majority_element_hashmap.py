def majority_element(nums: list[int]) -> int:
    map = {}
    for num in nums:
        if num not in map:
            map[num] = 1
        else:
            map[num] += 1

    for k, v in map.items():
        if v > (len(nums)/2):
            return k

if __name__ == "__main__":
    nums = [2,2,1,1,1,2,2]
    print(majority_element(nums))