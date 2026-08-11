nums = [-1,0,3,5,9,12]
target = 2
def bisearch(nums,tar):
    left = 0
    right = len(nums) -1
    while left<=right:
        mid = left + (right - left) // 2
        if tar<nums[mid]:
            right = mid - 1
        elif  tar>nums[mid]:
            left = mid + 1
        else:
            return mid
    return -1
res = bisearch(nums,target)
print(res)







