num=int(input())
i=0
count=0
while num>0:
    if num%i==0:
        count+=1
if count==1:
    print("prime")
else:
    print("not a prime")
        
    
