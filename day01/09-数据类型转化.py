ageStr = input('请录入您的年龄：')
print(type(ageStr))

age = int(ageStr)

print(type(age))
print(f'您的年龄是{age}, 10年后您的年龄是{age + 10}')
print('-' * 10)

# 把数字10转化成字符串10
print(type(str(10)))
print(type(float('10.3')))

# int() 函数对浮点数进行转换时，并不是报错，而是截断小数部分，只保留整数，并且不会进行四舍五入
print(type(int(10.3)))
print(int(10.3))
print('-' * 10)

# 补充示例
print(int(10.9))
print(int(-10.3))
print(int(0.999))