def common_items(a,b):
  common_list=[]
  for x in a:
    if x in b and x not in common_list:
      common_list.append(x)
  return common_list
print(common_items([1, 2, 3], [3, 1]))
print(common_items([4, 4], [4]))
print(common_items([1, 2], [5, 6]))
print(common_items([], [1]))
print(common_items([5, 2, 8, 2], [2, 5, 7]))
