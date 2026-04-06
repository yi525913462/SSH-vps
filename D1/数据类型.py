#注释     快捷键Ctrl+/
'''
#单引号
#多行注释
'''
"""
#多引号
#多行注释
"""
'''
关键字/保留字体 不能使用
python 有35个关键字

复制的快捷键 ctrl+d
复制的快捷键 ctrl+d
复制的快捷键 ctrl+d
'''
print(100+100+200)
print("100+100+200")       #""代表原始输出无需计算

#type （变量名）
#1.整型数据 int (intcgcr)
num1 = 999      #输出格式
print(f"nem1 ={num1}, type(num1) = {type(num1)}") #f输出类型
numl = (999)

#2.浮点型（小数）float
num2 = 66.6
print(f"nem2 ={num2}, type(num2) = {type(num2)}")

#3.bool 布尔型 >只有两个结果，真或者假 （True/False）
is_visted = True
print(f"is_visted ={is_visted}, type(is_visted) = {type(is_visted)}")

#4.字符串类型 > 三种书写格式  单引号 双引号 三引号（多行数据书写） str >string
#好处：嵌套书写非常简单，不需要转移
#定义一个变量
name1 = '易'
name2 = "易"
name3 = '''易'''
name4 = """
            易
            文
            鑫
            """
print(f"name1 ={name1}, type(name1) = {type(name1)}")

#高级数据类型（存贮多个数据的类型）
#5.列表类型（list）：有序，可重复 可扩展
name5 =["张三","李四","王五","赵六","孙七"]
print(f"name5 ={name5}, type(name5) = {type(name5)}")

#6.元组类型(tuple)：有序 可重复 不扩展
name6 =("张三","李四","王五","赵六","孙七")
print(f"name6 ={name6}, type(name6) = {type(name6)}")

#7.集合(set):无序(通过一套算法实现) 不可重复 可扩展
name7 = {"张三", "李四", "王五", "赵六", "孙七"}
print(f"name7 ={name7}, type(name7) = {type(name7)}")

#8.字典类型（dict）：key > valuc 键值对
stu_dict = {"stu_id":"1001","name":"张三","age":18,"score":100}
print(f"stu_dict ={stu_dict}, type(stu_dict) = {type(stu_dict)}")









