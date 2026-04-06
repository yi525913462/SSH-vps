"""
    算数运算符
    标准算术运算符     加（+）减（-）乘（*）除（/）整除（//）
    取余运算符         %
    幂运算符           **



"""
"""
#input 返回的结果是str类型的结果
num1 = input("请输入第一个整型数值")
num2 = input("请输入第二个整型数值")

#sum  求和
sum = num1 + num2
print(f"sum = {sum}")   #1020

#类型转换1：
sum = int(num1) + int(num2)
print(f"sum = {sum}")

#类型转换2：
num1 = int(input("请输入第一个整型数值"))
num2 = int(input("请输入第二个整型数值"))
sum = num1 + num2
print(f"sum = {sum}")
"""

#课堂练习:某超市TShirt的单价是56.5，裤子的单价是89.8，
#凤姐买了3件TShirt，5条裤子，请写程序计算凤姐一共该给多少钱
#如果是老板生日，全场打88折，凤姐又需要付多少钱呢?

#1.定义数值
t_shirt = float(input("请输入t_shirt的单价"))
pants = float(input("请输入裤子的单价"))

t_shirt_count = int(input("请输入t_shirt的数量"))
pants_count = int(input("请输入裤子的数量"))

#2.数值运算
normal_price = t_shirt * t_shirt_count + pants * pants_count
print(f"normal_price = {normal_price}")

#3.计算折扣
discount = 0.88

#2.计算折扣价格
discount_price = normal_price * discount
print(f"discount_price = {discount_price}")







