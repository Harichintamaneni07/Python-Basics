def find_max(nums):
    max_number = float('-inf')

    for x in nums:
        if x > max_number:
            max_number = x

    return max_number


print(find_max([4, 9, 2, 7]))
print(find_max([9, 4, 7]))
print(find_max([-4, -9, -2]))
print(find_max([5, 5]))
