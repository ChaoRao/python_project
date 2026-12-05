"""
变量定义
"""

a1=1
a2=1.2
a3="hello"
a4=[1,1.2,"hello"]
# a5=[a1,a2,a3]
a6={
    "a1":a1,
    "a2":a2,
    "a3":a3,
    "a4":a4
}
# a7=[("name","张三"),("age",6,8)]
# a8=True
# print("a1:",a1,"type:",type(a1).__name__)
# print("a2:",a2,"type:",type(a2).__name__)
# print("a3:",a3,"type:",type(a3).__name__)
# print("a4:",a4,"type:",type(a4).__name__)
# print("a5:",a5,"type:",type(a5).__name__)
# print("a6:",a6,"type:",type(a6).__name__)
# print("a7:",a7,"type:",type(a7).__name__)
# print("a8:",a8,"type:",type(a8).__name__)
#
#
# for item in a5:
#     print(item)
#
for key,value in a6.items():
    if type(value) is int:
        print(f"这是一个整数：{key}",value)
    elif type(value) is float:
        print(f"这是一个浮点数：{key}",value)
    elif type(value) is str:
        print(f"这是一个字符串：{key}",value)
    elif type(value) is list:
        print(f"这是一个列表：{key}",value)
    else:
        print(f"这是其他类型：{key}",value)
#
# match a1:
#     case 1:
#         print("a1 is 1")
#     case 2:
#         print("a1 is 2")
#     case _:
#         print("a1 is something else")
#
#
# a9=(0.5,0.6)
# x,y=a9
# print("X轴:",x,"Y轴:",y)

a=[1,2,3]
for i in a:
    print(i)
b={
    "a":1,
    "b":2,
    "c":3
}
for k,v in b.items():
    print(k,v)

a6=True
a7=False





