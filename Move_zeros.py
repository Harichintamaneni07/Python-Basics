def move_zeros(nums):
  new_list=[]
  zero_count=0
  for x in nums:
    if x==0:
      zero_count+=1
    else:
      new_list.append(x)
  return new_list + [0] * zero_count

print(move_zeros([0, 1, 0, 3, 12]))
print(move_zeros([0, 0]))
print(move_zeros([]))
print(move_zeros([4, 0, 1]))
