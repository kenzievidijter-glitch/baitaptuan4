#W4A14
#[GCD]
#Cho hai số m và n là hai số nguyên dương nhập từ bàn phím. Viết chương trình
#tìm ước chung lớn nhất của hai số m và n.
m,n= map(int, input().split())
if m>n:
    m,n=n,m
for i in range(m,0,-1):
    if m%i==0 and n%i==0:
        print(i)
        break
