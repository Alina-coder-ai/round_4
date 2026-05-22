# This program use to make a multiplication table.
# n = int(input("Please enter a number: "))
# for i in range(n,(n*10)+1,n):
#     print(i)
# jb completely ko rokna hoga tb break use karenge aur jb kisi particular number ko skip karna hoga tb continue use karenge.
# for i in range(1,11):
    # if i == 5:
        # break
    # print(i)
# jb i == 5 hoga to loop break ho jayega aur uske baad ke numbers print nahi honge.
for i in range(1,11):
    if i == 5:
     continue
    print(i)

for i in range(1,15):
    if i == 17:
        break
else: 
    print("This is else block")