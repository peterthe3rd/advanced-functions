list1=[1,2,3]
list2=["a","b","c"]
list3=list(zip(list1,list2))
print(list3)

num1=[10,20,30,40]
num2=[100,200,300,400]
for a,b in zip(num1,num2[::-1]):
    print(a,b)  

stock=['apple','google','msft']
price=[2900,2650,2625]
stockprice={stock:price for stock, price in zip(stock,price)}
print(stockprice)