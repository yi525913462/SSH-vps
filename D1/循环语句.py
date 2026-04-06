"""
    循环语句
    python 又两个核心循环
    while 循环 按照条件循环
    for 循环 按照次数循环

    核心逻辑
    条件为：true    一直循环
    条件为：false   结束循环

    while true      死循环

    for 循环
    查看序列有没有数值
    有则 取数值
    没有则 结束

    range函数
    range（stop）：从0开始生成，range（5） ：0,1,2,3,4
    range(start,stop):从start开始，到stop结束。range（1,6）：1,2,3,4,5
    range(start,stop,step):步长为step(间隔)，range（1，10，3）：1，4，7
"""
from itertools import count

# print("你好！")

#输出五次问候
# while 条件：
#     循环体（需要重复执行的代码）
#     更新次数

# count = 1
# while count <= 5:
#     print("你好！")
#     count += 1

# i = 1
# rs = 0
# while i <= 100 :
#     rs += i
#     i += 1
# print(rs)

#寻找3排6列（）


# row = 1
# while row <= 3:
#     column = 1
#     while column <= 6:
#         print(f"第{row}排第{column}列",end="\t")
#         column += 1
#     print()
#     row += 1

# s = "yiyu"
# #for 变量 in 可迭代对象：
# #逐一取出对象里面的每一个元素
# for char in s:
#     print(char + "哈哈",end = "\t")
# print()
# for i in "123456":
#     print(i,end = "\t")
# print()
# for i in range(1,11):
#     print(i,end = "\t")
# print()
# for i in range(1,11,3):
#     print(i,end = "\t")
# print()
# #用for循环计算1到100的和
# rs = 0
# for i in range(1,101):
#     rs += i
# print(rs)

# for row in range(1,4):
#     for column in range(1,7):
#         print(f"第{row}排第{column}列",end="\t")
#     print()for row in range(1,4):
#     for column in range(1,7):
#         print(f"第{row}排第{column}列",end="\t")
#     print()


#
# if True:
#     print(123)
# #循环控制： break 和 continue
#
for i in range(1,6):
    print(f"吃了第{i}个苹果")
#吃到第三个苹果的时候吃饱了
    if i ==3:
        print("吃好了")
        break   #退出循环
else:   #循环异常结束则不会执行
    print("循环正常结束")

for i in range(1,6):
#吃到第三个苹果的时候有虫子
     if i ==3:
         print(f"第{i}个苹果有虫子")
         continue    #跳过当前次数 继续执行
     print(f"吃了第{i}个苹果")
else:
    print("循环正常结束")


# while 和 for 循环 怎么选
#核心逻辑：条件成立就循环                遍历元素/固定次数就循环
#适合场景：不确定循环次数（按照条件停止）   确定次数/遍历可迭代对象
#代码复杂度：需要手动更新条件（避免死循环）  无需手动，代码更简洁
#实例场景：等待用户输入“退出”后停止         遍历列表/计算从1到n的和

#用while循环写一个用户登陆

#写一个99乘法表






