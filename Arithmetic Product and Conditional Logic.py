#METHOD 1

#a=int(input("enter the value of a"))
#b=int(input("enter the value of b"))

#product=a*b
#sum=a+b

#if product>=1000:
   # print(product)
#else:
   # print(sum)  

#METHOD 2 
def multiplication_or_sum(num1,num2):
    product=num1*num2

    if product<=1000:
        return product

    else:
        return num1 + num2

result=multiplication_or_sum(10,999)
print(result)
  
    
