def sec_find_max(nums):
    max_number = float('-inf')
    sec_max = float('-inf')

    for x in nums:
        if x > max_number:
            sec_max = max_number
            max_number = x
        elif x < max_number and x > sec_max:
            sec_max = x

    return sec_max if sec_max != float('-inf') else None


print(sec_find_max([4, 9, 2, 7]))
print(sec_find_max([9, 4, 7]))
print(sec_find_max([-4, -9, -2]))
print(sec_find_max([5, 5]))
