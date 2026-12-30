def missing_number(nums):
  last_number=len(nums)+1
  for i in range(1,last_number+1):
    if i not in nums:
      return i
  return None
print(missing_number([3, 1, 4]))
print(missing_number([2, 3]))
print(missing_number([1, 2, 3, 5, 6]))
print(missing_number([1]))
print(missing_number([1, 2, 3]))
