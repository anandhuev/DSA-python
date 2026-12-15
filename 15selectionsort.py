# def selectionsort(num):
#     n = len(num)
#     for i in range(n):
#         minidx= i
#         for j in range(i+1,n):
#             if num[j]<num[minidx]:
#                 minidx= j
#         num[i], num[minidx] = num[minidx], num[i]
#     return num
# num = [6,4,3,5,8,0,2,1,2]
# print(selectionsort(num))

def selectionsortdesc(num):
    n = len(num)
    for i in range(n):
        maxidx = i
        for j in range(i+1,n):
            if num[j]>num[maxidx]:
                maxidx = j
        num[i], num[maxidx] = num[maxidx], num[i]
    return num
num = [1,2,3,4,6,7,8,9]
print(selectionsortdesc(num))