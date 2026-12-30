def has_duplicate(nums):
  seen=set()
  for x in nums:
    if x not in seen :
      seen.add(x)
    else:
      return True
  return False
print(has_duplicate([3, 1, 3]))
print(has_duplicate([4, 9, 2]))
print(has_duplicate([]))
print(has_duplicate([7, 7]))
