def find_max(nums):
    max_number = float('-inf')

    for x in nums:
        if x > max_number:
            max_number = x

    return max_number if nums else  None


print(find_max([]))
print(find_max([0, -3]))
print(find_max([4, 9, 2, 7]))
