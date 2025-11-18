num1=[1,2,3]
num2=[4,5,6]
result = list(map(lambda x, y: x + y, num1, num2))
print(result)

nums = [1, 2, 3, 4, 5]
def square(x):
    return x * x
squarednum=map(square, nums)
print(list(squarednum))