name = '刘亦菲'
age = 33
sid = 6
salary = 1000.31523

# 1.普通方式输出:
print(name)
print(age)
print(sid)
print(salary)

# 上述方式优化版,可以同时输出多个变量
print(name, age, sid, salary)
print('--------------')

# 2.占位符输出:%s表示字符串，%d表示整数，%f表示小数.(如果变量不用括号括起来会报错，因为%后面只认第一个逗号前的name)
print('%s, %d, %d, %f' % (name, age, sid, salary))

# 细节：浮点型保留2位
print('%s, %d, %d, %.2f' % (name, age, sid, salary))

# 细节：学号一共是5位，不够用 0 补齐(05d的意思是一共有5位，不够用0补齐)
print('%s, %d, %05d, %f' % (name, age, sid, salary))

# 细节：学号一共是5位，不够用 空格 补齐(注意不要加空格直接5d即可)
print('%s, %d, %5d, %f' % (name, age, sid, salary))

# 3.格式化(format)输出，这个是Python3.X的特性，即约升级写法变的越简单了.
print(f'{name}, {age}, {sid}, {salary}')

# 格式化输出并保留小数位.(round是四舍五入的意思)
print(f'{name}, {age}, {sid}, {round(salary, 2)}')
print('--------------')

# 指定行分隔符输出
print('hello')
print('world')

# 该代码默认的写法是(\n表示换行)
print('hello', end='\n')
print('world')

# 该代码默认的写法是(\t表示4个空格)
print('hello', end='\t')
print('world')

print('aa', end='@@')
print('bb', end='@\n')
print('--------------')


# 5.补充：如何输出百分比，格式化输出写法.
name = '刘亦菲'
count = 3
print(f'{name}, {count}%')

# 占位符输出写法(%d表示整数，在接一个%会报错，因为它不知道是表示什么，所以需要再写一个%，即%%表示1个%)
print('%s, %d%%' % (name, count))
print('%s, %d%s' % (name, count, name))
