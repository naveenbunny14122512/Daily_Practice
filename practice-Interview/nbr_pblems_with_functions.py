# write a program to find whether the given  number is palprime or not
# example: 2,3,5,11,1

def palprime(num):
    temp_num=num
    rev_num=0
    while num!=0:
        rem=num%10
        rev_num=rev_num * 10+rem
        num//=10
    if temp_num == rev_num:
        for i in range(2,rev_num):  
            if rev_num % i == 0:
                return False
        return True       # The Most beauty of functions is maximum of times 
    return False          # no need of else block and break while return Something.            
number=int(input("Enter a number to find palprime: "))
print(palprime(number))
