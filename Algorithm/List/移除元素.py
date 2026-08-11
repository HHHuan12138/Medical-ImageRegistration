def remove(nums,tar):
    for i in range(len(nums)):
        if tar == nums[i]:
            for j in range(i+1,len(nums)):
                nums[j-1] = nums[j]
    return 


nums = [0,1,2,2,3,0,4,2]
val = 2
res1= remove(nums,val)
print(res1,nums[0:res1])


