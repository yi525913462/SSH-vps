"""
自负床，整型，浮点之间的转换
srt int float
    1.整点    int（变量）`        10
    2.浮点    float（变量）       10.10
    3.字符串   srt（变量）        "10"
"""
#srt（字符串）
num1 = "10"
num2 = "20"

#网页中获取的数据（input标签），都是字符串
result = num1 + num2    #运算
print(f"type(num1) = {type(num1)}.type(num2) = {type(num2)}")
print(f"fesult = {result}")

#将字符串转换为整点(int)
n1 = int(num1)
n2 = int(num2)

result = n1 + n2
print(f"type(n1) = {type(n1)}.type(n2) = {type(n2)}")
print(f"result = {result}")

# result = int(num1) + int(num2)
# print(result)

# 浮点（float）
f1 = 66.66
f2 = 88.88

result = f1 + f2
print(f"result = {result}")
#浮点型转换整型 直接丢弃小数点
i1 = int(f1)
i2 = int(f2)
result = i1 + i2
print(f"result = {result}") #66+88=154


# int转换float 是没问题





