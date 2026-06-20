# student = {

#     "name": "Naveen",
#     "age": 21,
#     "course": "Python",
#     "city": "Mumbai",
#     "college": "ABC College",
#     "marks": 92,
#     "grade": "A",
#     "phone": 9876543210,
#     "email": "naveenbunny14122512@gmail.com",
#     "passed": True
# }
# del student["passed"]
# student.update({"city":"Banglore",
#                 "phone":6304045906, "passed":True})
# print(student.pop("grade"))
# student1=student.copy()
# print(id(student))
# print(id(student1))
# import copy
# l1 = ["1234",[1,2,3],["Bunny","Naveen","Praveen"]]
# s=l1.copy()
# d=copy.deepcopy(l1)
# d[2].append(4)
# s[1].append(14)
# print(l1)
# print(s)
# print(d)

# x = 10

# def test():
#     global x
#     print(x+20)
#     print(x)
#     x = 20
#     print(x)

# test()

# a = [[0]*3]*3
# a[2][0] = 1
# print(a)

# s = {1,2,3}
# s.add(2)
# print(s)
# print(10.0)

# z="MounikaReddy"
# print(z.rindex('d'))
# # print(m)
# print(z.index('d'))

# s='we are in party'
# # print(s.index('a',3,13))
# print(s.find("zz"))
# for i in a:
#     a=a+i
# print(a)
# print(id(a))
# a={'p':20,'q':30,'r':50,'s':200}
# print(a.popitem())

# write a code for the given o/p.
# [13, 13, 16]

# l=[[2,3,6],
   
#    [4,5,7],
   
#    [7,5,3]]
# l2=[]
# for i in range(len(l)):
#     row=0
#     for j in range(len(l)):
#         row+=l[j][i]
#     l2.append(row)
# print(l2)

# write a program to print the given o/p
# [11, 16, 15]

# l=[[2,3,6],
   
#    [4,5,7],
   
#    [7,5,3]]
# l2=[]
# for i in range(len(l)):
#     row=0
#     for j in range(len(l)):
#         row+=l[i][j]
#     l2.append(row)
# print(l2)

# Write a program to print the given o/p
# [6, 7, 7]

# l=[[2,3,6],
   
#    [4,5,7],
   
#    [7,5,3]]
# l2=[]
# for i in range(len(l)):
#     for j in range(len(l)):
#         row=max(l[i])
#     l2.append(row)
# print(l2)

# Write a program to print the given o/p
# [2, 4, 3]

# l=[[2,3,6],
   
#    [4,5,7],
   
#    [7,5,3]]
# l2=[]
# for i in range(len(l)):
#     for j in range(len(l)):
#         row=min(l[i])
#     l2.append(row)
# print(l2)

# write a program to print the given o/p
# [10]

# l=[[2,3,6],
   
#    [4,5,7],

#    [7,5,3]]
# l2=[]
# row=0
# for i in range(len(l)):
#     for j in range(len(l)):
#         row+=l[j][i+j]
#     l2.append(row)
#     break
# print(l2)

# l=[[2,3,6],
   
#    [4,5,7],

#    [7,5,3]]
# l2=[]
# row=0
# for i in range(len(l)-1,0,-1):
#     for j in range(len(l)):
#         row+=l[j][i-j]
#     l2.append(row)
#     break
# print(l2)




 