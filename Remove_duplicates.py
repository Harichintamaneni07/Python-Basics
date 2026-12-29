def remove_duplicates(nums):
  result_list=[]
  for x in nums:
     if x not in result_list:
         result_list.append(x)
  return result_list

print(remove_duplicates([3, 1, 3, 2, 1]))
print(remove_duplicates([5, 5, 5]))
print(remove_duplicates([]))






