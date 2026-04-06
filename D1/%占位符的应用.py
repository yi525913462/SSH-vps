"""
练习
1.定义字符串变量name，输出 我的名字叫小明，请多多关照!
2.定义字符串变量name，agc，输出我的名字叫小明，今年18岁，请多多关照!
3.定义整数变量student_no，输出我的学号是 000001
4.定义小数price、weight、money,输出苹果单价9.00元/斤,购买了5.00斤，需要支付45.00元
5.定义一个小数scale，输出数据比例是10.00%
"""

# 2.定义字符串变量name，agc，输出我的名字叫小明，今年18岁，请多多关照!
name = "小明"
age = 18
# %s 表示占位符
print (f"我的名字叫 %s，今年%d，请多多关照"%(name,age,))

# 3.定义整数变量student_no，输出我的学号是 000001
student_no = 1 #整型数值不能以0开头
# 整型占位符 %d
# %06d 整型必须是六位，如不足用0补齐
print ("我的学号是%06d" % student_no )

# 4.定义小数price、weight、money,输出苹果单价9.00元/斤,购买了5.00斤，需要支付45.00元
price = 9.00
weight = 5.00
money = price * weight
# %f 浮点型占位符 %1.f %.2f 保留小数点后 1/2 位
print ("苹果单价 %.2f 元/斤,购买了 %.2f 斤，需要支付 %.2f 元" % (price,weight,money))

# 5.定义一个小数scale，输出数据比例是10.00%
scale = 10
# %是python中的特殊字符 输出一个% 需要写%%
print ("数据比例是%.2f%%"%scale)

# """
#  转移字符
#      t   字符t     \t  水平子表符
#      n   字符n     \n  换行符
#      \   字符斜杠   \\  转移字符
#      %   字符百分百  %%  转移字符
# """

num1 = 10
num2 = 20
print(num1,num2,)

# print (f"")
print(f"num1 = {num1},num2 = {num2}")

#.format()填充参数
#计算机从0开始数数
print("num1 = {0},num2 = {1}".format(num1,num2))




