def reverse_list(nums):
  rev_list=[]
  n=len(nums)
  for x in range(n-1,-1,-1):
    rev_list.append(nums[x])
  return rev_list
print(reverse_list([4, 9, 2, 7]))
print(reverse_list([1, 2, 3, 4, 5, 6]))
print(reverse_list([8]))
print(reverse_list([]))
