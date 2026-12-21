"""
a=int(input())
b=int(input())
print("intger",a//b)
print("float",a/b)
print("Remainder",a%b)


for i in range(1,6):
    print("*" *i)

for i in range(1,6):
    print(" "*(5-i)+"*"*i)
  
t3=(56,62.5,"apple",[1,2,3], True)
print(t3)

for i in t3:
    print(i)

print(t3[3][1])

t1=(21,"abc",95)
roll_no,name,marks=t1
print(name)

a=(5)
print(type(a))

b=(5,)
print(type(b))

t=(10,20,30,40,50)
print(t[-3])
print(t[0: ])
print(t[::2])
t.insert(1,100)

t1=(1,2)
t2=(3,4)
print(t1+t2)
print(t1*3)
print(3 in t1)
print(len(t1))

t=(1,2,2,3,2)
print(t.index(2))

marks=[[75,80],[89,88],[99,55]]
print(marks)
print(marks[0])
print(marks[1][1])
"""
A=[[1,2],[3,4]]
B=[[5,6],[7,8]]
for i in range(2):
    for j in range(2):
        print(A[i][j]+B[i][j],end=" ")
    print()
