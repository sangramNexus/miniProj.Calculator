def add(a,b):
    print(a+b)
    
def sub(a,b):
    print(a-b)
    
def mul(a,b):
    print(a*b)
    
def div(a,b):
    if(b==0):
        print("not possible")
    else:
        print(a/b)
        
        
        
list1=[]
list2=[]       
print("===WELCOME TO THE MID CALCULATOR===")
print(":( IMP: FOR NOW-")
print("We could only afford the service upto 3 numbers,")
print("More will come soon...")
n=int(input("PLEASE, Specify The Amount of Numbers You Wanna Involve: "))

    
if(n>3):
    print("invalid")

else:
    for i in range(1,n+1):
        num =int(input("~Enter the Number~: "))
        list1.append(num)
        if(i==n):
            break
        operation=int(input("for(+)==>1 / for(-)==>2 / for(*)==>3 / for(/)==>4: "))
        list2.append(operation)

    
    #print(list1)
    #print(list2)
    
    num1=list1[0]
    num2=list1[1]
    if(len(list1)>2):
        num3=list1[2]
    else:
        num4=list2[3]
        
    first_op=list2[0]
    if(len(list2)>1):
        sec_op=list2[1]
    else:
        thir_op=list2[2]
      
    a=num1+num2
    b=num1-num2
    c=num1*num2
    d=num1/num2
    
    
    
    a1=a+num3
    a2=a-num3
    a3=a*num3
    a4=a/num3
    
    b1=b+num3
    b2=b-num3
    b3=b*num3
    b4=b/num3
    
    c1=c+num3
    c2=c-num3
    c3=c*num3
    c4=c/num3
    
    d1=d+num3
    d2=d-num3
    d3=d*num3
    d4=d/num3

    #if (len(list1)>3 and len(list2)>2):
    
    
    if(len(list1)<2 and len(list2)<1):
        first_op=list2[0]
        num1=list1[0]
        num2=list1[1]
        if(first_op==1):
            add(num1,num2)
        elif(first_op==2):
            sub(num1,num2)
        elif(first_op==3):
            mul(num1,num2)
        elif(first_op==4):
            div(num1,num2)
            
            
    elif(len(list1)>2 and len(list2)>1):
        num1=list1[0]
        num2=list1[1]
        num3=list1[2]
        first_op=list2[0]
        sec_op=list2[1]
        
        a=num1+num2
        b=num1-num2
        c=num1*num2
        d=num1/num2
        if(first_op==1 and sec_op==1):
            add(a,num3)
        elif(first_op==1 and sec_op==2):
            sub(a,num3)
        elif(first_op==1 and sec_op==3):
            mul(a,num3)
        elif(first_op==1 and sec_op==4):
            div(a,num3)
        elif(first_op==2 and sec_op==1):
            add(b,num3)
        elif(first_op==2 and sec_op==2):
            sub(b,num3)
        elif(first_op==2 and sec_op==3):
            mul(b,num3)
        elif(first_op==2 and sec_op==4):
            div(b,num3)
        elif(first_op==3 and sec_op==1):
            add(c,num3)
        elif(first_op==3 and sec_op==2):
            sub(c,num3)
        elif(first_op==3 and sec_op==3):
            mul(c,num3)
        elif(first_op==3 and sec_op==4):
            div(c,num3)
        elif(first_op==4 and sec_op==1):
            add(d,num3)
        elif(first_op==4 and sec_op==2):
            sub(d,num3)
        elif(first_op==4 and sec_op==3):
            mul(d,num3)
        elif(first_op==4 and sec_op==4):
            div(d,num3)

            
            
    else:
        num1=list1[0]
        num2=list1[1]
        num3=list1[2]
        num4=list2[3]
        first_op=list2[0]
        sec_op=list2[1]
        thir_op=list2[2]
        
        
        a=num1+num2
        b=num1-num2
        c=num1*num2
        d=num1/num2
        
        a1=a+num3
        a2=a-num3
        a3=a*num3
        a4=a/num3
        
        b1=b+num3
        b2=b-num3
        b3=b*num3
        b4=b/num3
        
        c1=c+num3
        c2=c-num3
        c3=c*num3
        c4=c/num3
        
        d1=d+num3
        d2=d-num3
        d3=d*num3
        d4=d/num3
        
        
        
        if(first_op==4 and sec_op==1 and thir_op==1):
            add(b1,num4)
        elif(first_op==4 and sec_op==1 and thir_op==2):
            sub(b1,num4)
        elif(first_op==4 and sec_op==1 and thir_op==3):
            mul(b1,num4)
        elif(first_op==4 and sec_op==1 and thir_op==4):
            div(b1,num4)
        elif(first_op==4 and sec_op==2 and thir_op==1):
            add(b2,num4)
        elif(first_op==4 and sec_op==2 and thir_op==2):
            sub(b2,num4)
        elif(first_op==4 and sec_op==2 and thir_op==3):
            mul(b2,num4)
        elif(first_op==4 and sec_op==2 and thir_op==4):
            div(b2,num4)
        elif(first_op==4 and sec_op==3 and thir_op==1):
            add(b3,num4)
        elif(first_op==4 and sec_op==3 and thir_op==2):
            sub(b3,num4)
        elif(first_op==4 and sec_op==3 and thir_op==3):
            mul(b3,num4)
        elif(first_op==4 and sec_op==3 and thir_op==4):
            div(b3,num4)
        elif(first_op==4 and sec_op==4 and thir_op==1):
            add(b4,num4)
        elif(first_op==4 and sec_op==4 and thir_op==2):
            sub(b4,num4)
        elif(first_op==4 and sec_op==4 and thir_op==3):
            mul(b4,num4)
        elif(first_op==4 and sec_op==4 and thir_op==4):
            div(b4,num4)
            
        elif(first_op==2 and sec_op==1 and thir_op==1):
            add(c1,num4)
        elif(first_op==2 and sec_op==1 and thir_op==2):
            sub(c1,num4)
        elif(first_op==2 and sec_op==1 and thir_op==3):
            mul(c1,num4)
        elif(first_op==2 and sec_op==1 and thir_op==4):
            div(c1,num4)
        elif(first_op==2 and sec_op==2 and thir_op==1):
            add(c2,num4)
        elif(first_op==2 and sec_op==2 and thir_op==2):
            sub(c2,num4)
        elif(first_op==2 and sec_op==2 and thir_op==3):
            mul(c2,num4)
        elif(first_op==2 and sec_op==2 and thir_op==4):
            div(c2,num4)
        elif(first_op==2 and sec_op==3 and thir_op==1):
            add(c3,num4)
        elif(first_op==2 and sec_op==3 and thir_op==2):
            sub(c3,num4)
        elif(first_op==2 and sec_op==3 and thir_op==3):
            mul(c3,num4)
        elif(first_op==2 and sec_op==3 and thir_op==4):
            div(c3,num4)
        elif(first_op==2 and sec_op==4 and thir_op==1):
            add(c4,num4)
        elif(first_op==2 and sec_op==4 and thir_op==2):
            sub(c4,num4)
        elif(first_op==2 and sec_op==4 and thir_op==3):
            mul(c4,num4)
        elif(first_op==2 and sec_op==4 and thir_op==4):
            div(c4,num4)
        
        elif(first_op==3 and sec_op==1 and thir_op==1):
            add(d1,num4)
        elif(first_op==3 and sec_op==1 and thir_op==2):
            sub(d1,num4)
        elif(first_op==3 and sec_op==1 and thir_op==3):
            mul(d1,num4)
        elif(first_op==3 and sec_op==1 and thir_op==4):
            div(d1,num4)
        elif(first_op==3 and sec_op==2 and thir_op==1):
            add(d2,num4)
        elif(first_op==3 and sec_op==2 and thir_op==2):
            sub(d2,num4)
        elif(first_op==3 and sec_op==2 and thir_op==3):
            mul(d2,num4)
        elif(first_op==3 and sec_op==2 and thir_op==4):
            div(d2,num4)
        elif(first_op==3 and sec_op==3 and thir_op==1):
            add(d3,num4)
        elif(first_op==3 and sec_op==3 and thir_op==2):
            sub(d3,num4)
        elif(first_op==3 and sec_op==3 and thir_op==3):
            mul(d3,num4)
        elif(first_op==3 and sec_op==3 and thir_op==4):
            div(d3,num4)
        elif(first_op==3 and sec_op==4 and thir_op==1):
            add(d4,num4)
        elif(first_op==3 and sec_op==4 and thir_op==2):
            sub(d4,num4)
        elif(first_op==3 and sec_op==4 and thir_op==3):
            mul(d4,num4)
        elif(first_op==3 and sec_op==4 and thir_op==4):
            div(d4,num4)
            
        elif(first_op==1 and sec_op==1 and thir_op==1):
            add(a1,num4)
        elif(first_op==1 and sec_op==1 and thir_op==2):
            sub(a1,num4)
        elif(first_op==1 and sec_op==1 and thir_op==3):
            mul(a1,num4)
        elif(first_op==1 and sec_op==1 and thir_op==4):
            div(a1,num4)
        elif(first_op==1 and sec_op==2 and thir_op==1):
            add(a2,num4)
        elif(first_op==1 and sec_op==2 and thir_op==2):
            sub(a2,num4)
        elif(first_op==1 and sec_op==2 and thir_op==3):
            mul(a2,num4)
        elif(first_op==1 and sec_op==2 and thir_op==4):
            div(a2,num4)
        elif(first_op==1 and sec_op==3 and thir_op==1):
            add(a3,num4)
        elif(first_op==1 and sec_op==3 and thir_op==2):
            sub(a3,num4)
        elif(first_op==1 and sec_op==3 and thir_op==3):
            mul(a3,num4)
        elif(first_op==1 and sec_op==3 and thir_op==4):
            div(a3,num4)
        elif(first_op==1 and sec_op==4 and thir_op==1):
            add(a4,num4)
        elif(first_op==1 and sec_op==4 and thir_op==2):
            sub(a4,num4)
        elif(first_op==1 and sec_op==4 and thir_op==3):
            mul(a4,num4)
        elif(first_op==1 and sec_op==4 and thir_op==4):
            div(a4,num4)    

    

    
    
    