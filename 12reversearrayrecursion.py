# def func(arr,l,r):
#     if l>= r:
#         return
#     arr[l], arr[r] = arr[r],arr[l]
#     func(arr,l+1,r-1)
# def revarr(nums, l,r):
#     func(nums,l,r)

# num = [3,4,4,1,4,6,8,9,3,8,2,3,1]
# revarr(num, 2,len(num) - 2)
# print(num)

num = [3,4,4,1,4,6,8,9,3,8,2,3,1]
l = 0
r= len(num)-1
while l<r:
    num[l], num[r]=num[r], num[l]
    l+=1
    r-=1
print(num)