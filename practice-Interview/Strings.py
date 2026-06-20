### Frequency Characters

# l=[]
# n=input() 
# for i in range(n):
#     a=int(input())
#     l.append(a)

# d={}
# for i in l:
#     if i in d :
#         d[i]+=1
#     else:
#         d[i]=1
# # print(d) 
# v=[]
# for j in d.values():
#     v.append(j)   
# # # print(v)
# # maxx=max(d.values)
# maxx=v[0]
# for num in v:
#     if num>maxx:
#         maxx=num
        
# for k,v in d.items():
#     if v==maxx:
#         print(f"{k}:{v}")
    
#### Anagram


# class anagram:
#     def __init__(self,str1, str2):
#         self.str1=str1
#         self.str2=str2
#     def find_anagram(self,str1,str2):
#         self.str1=str1
#         self.str2=str2
        
#         if len(self.str1) != len(str2):
#             return "Not an Anagram"
#         else:
#             for i in str1:
#                 if self.str1.count(i) != self.str2.count(i):
#                     return "Not an Anagram"
#                     break
#             else:
#                 return "Anagram"
# a=input()
# b=input()
# A1=anagram(a,b)
# print(A1.find_anagram(a,b))


   

### Palindrome 

# s = input()

# ln = len(s)

# for i in range(ln // 2):

#     if s[i] != s[ln - i - 1]:

#         print("Not a Palindrome")
#         break

# else:
#     print("Yes its Palindrome")


a=input()
b=list(a)
for i in range(len(b)):
    if i % 2 != 0:
        temp=b[i-1]
        b[i-1]=b[i]
        b[i]=temp
c="".join(b)
print(type(c))