#while loop
s= "malayalam"
n = len(s)-1
l = 0
r = n
# ispal = True
# while l<r:
#     if s[l]!=s[r]:
#         ispal=False
#         break
#     l+=1
#     r-=1
# print(ispal)

#recursion
def func(s, left,right):
    if left>=right:
        return True
    if s[left]!=s[right]:
        return False
    return func(s, left+1, right-1)

print(func(s, l,r))
    