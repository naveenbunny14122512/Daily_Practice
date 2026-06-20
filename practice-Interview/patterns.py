# Normal Right Angle Triangle with empty space in the middle.

5
'''
*         
* *       
*   *     
*     *   
* * * * * 

'''

# n=int(input("Enter a value to design"))
# for i in range(n):
#     for j in range(n):
#         if j==0 or i==n-1 or i==j :
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()
    
# opposite left corner right angle triangle of  normal right Right Triangle with empty space in middle
'''
* * * * * 
  *     * 
    *   * 
      * * 
        * 
'''
# n=int(input("Enter a value to design"))
# for i in range(n):
#     for j in range(n):
#         if i==0 or j==n-1 or i==j :
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()

# Mirror image of normal  right angle  triangle  with empty space
'''
        * 
      * *
    *   *
  *     *
* * * * *
'''

# n=int(input("Enter a value to design"))
# for i in range(n):
#     for j in range(n):
#         if i==n-1 or j==n-1 or i+j==n-1:
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
#     print()


# 1st corner Reverse Right angle Triangle of normal right angle triangle

"""
* * * * * 
*     *   
*   *     
* *       
* 

"""

# n=int(input("Enter a value to design"))
# for i in range(n):
#     for j in range(n):
#         if j==0 or i==0 or i+j==n-1 :
#             print("*",end=" ")
#         else:
#             print(" ",end=" ")
            
#     print()

# print the below pattern 

'''
1 
2 2 
3 3 3 
4 4 4 4 
5 5 5 5 5
 
'''
# n=int(input("Enter a value to design"))
# for i in range(n+1):
#     for j in range(1,i+1):
#         print(i,end=" ")
#     print() 

# print the below pattern
'''

5 4 3 2 1 
  4 3 2 1 
    3 2 1 
      2 1 
        1 
        
'''
# n=int(input("Enter a value to design"))
# st=5
# sp=0
# for i in range(n):
#     for k in range(sp):
#         print(" ",end=' ')
#     for j in range(st,0,-1):
#         print(j,end=" ")
        
#     print()
#     st-=1
#     sp+=1
    
# print the below pattern

''' 
        1
      2 2
    3 3 3
  4 4 4 4
5 5 5 5 5

'''

# n=int(input("Enter a value to design"))
# st=1
# sp=5
# for i in range(n+1):                        
#     for k in range(sp):         
#         print(" ",end=' ')
#     for j in range(1,st):
#         print(i,end=" ")
        
#     print()
#     st+=1
#     sp-=1

# print the below pattern

'''
        A 
      A B C 
    A B C D E 
  A B C D E F G 
A B C D E F G H I 

'''


# n=int(input("Enter a number to design a pattern"))
# sp=n-1
# st=1
# for i in range(n):
#   for j in range(sp):
#     print(" ",end=" ")
#   for k in range(st):
#     print(chr(64+k+1),end=" ")
    
#   print()
    
#   st+=2
#   sp-=1

# print the below pattern 

'''
        A 
      A B A 
    A B C B A 
  A B C D C B A 
A B C D E D C B A 

'''

# n=int(input("Enter a number to design a pattern: "))
# sp=n-1
# st=1
# for i in range(n):
#     num=1
#     for j in range(sp):
#       print(" ",end=" ")
#     for k in range(st):
#         print(chr(64+num),end=" ")
#         if k<st//2:
#           num+=1
#         else:
#           num-=1
#     print()
#     num=1
#     st+=2
#     sp-=1

# print the below pattern
'''
    A 
  A B A 
A B C B A 
  A B A 
    A 
  
'''

# n=int(input("Enter a number to design a pattern: "))
# sp=n-1
# st=1
# for i in range(n):
#     num=1
#     for j in range(sp):
#       print(" ",end=" ")
#     for k in range(st):
#         print(chr(64+num),end=" ")
#         if k<st//2:
#           num+=1
#         else:
#           num-=1
#     print()
#     if i<n//2:
#       st+=2
#       sp-=1
#     else:
#       st-=2
#       sp+=1
# Print the below pattern
'''
    * 
  * * * 
* * * * * 
  * * * 
    * 
'''
      
# n=int(input("Enter a number to design a pattern: "))
# sp=n//2
# st=1
# for i in range(n):
#   for j in range(sp):
#     print(" ",end=" ")
#   for k in range(st):
#     print("*",end=" ")
    
#   print()
  
#   if i<n//2:
#     sp-=1
#     st+=2
#   else:
#     sp+=1
#     st-=2

# print the below pattern

'''
        * 
      *   * 
    *       * 
  *           * 
*               * 
  *           * 
    *       * 
      *   * 
        * 
'''

# n=int(input("Enter a number to design a pattern: "))
# sp=n//2
# st=1
# for i in range(n):
#   for j in range(sp):
#     print(" ",end=" ")
#   for k in range(st):
#     if k==0 or k==st-1:
#       print("*",end=" ")
#     else:
#       print(" ",end=" ")
#   print()
      
#   if i<n//2:      
#       st+=2
#       sp-=1
#   else:
#     st-=2
#     sp+=1

# print the below pattern

'''
*       * 
* *     * 
*   *   * 
*     * * 
*       * 
'''

# n=5
# for i in range(n):
#   for j in range(n):
#     if j==0 or j==n-1 or i==j:
#       print("*",end=" ")
#     else:
#       print(" ",end=" ")
#   print()

# print the below pattern
'''
  * * * * *   
*           * 
*           * 
* * * * * * * 
*           * 
*           * 
*           * 

'''

# n = int(input("Enter a number to design a pattern: "))
# for a in range(n):
#     for b in range(n):
#         if (b == 0 and a >= 1) or (b == n - 1 and a >= 1) or(a == 0 and 1 <= b <= n - 2) or (a == n // 2):
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()

    
    




  


    