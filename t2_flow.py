"""
流程控制
"""

a=1

if a>2:
    print("a大于2")
else:
    print("a不大于2")



match a:
    case 1:
        print("a是1")
    case 2:
        print("a是2")
    case _:
        print("a不是1也不是2")

while a<2:
    print("a小于2")
    a+=1 #a=a+1
while True:
    raise Exception("a不大于2")
    print("a不小于2",a)
print("a不小于2",a)
