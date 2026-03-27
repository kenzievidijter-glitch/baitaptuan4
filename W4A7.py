#W4A7
#"[LargestPrimeFactor]
#Nhập vào số nguyên dương n (n ≥ 2). Hãy in ra ước số nguyên tố lớn nhất của n."
import math

def uocnguyento_MAX(n):
    if n<2:
        return "Nhap sai n"
    max_so=-1
    while n%2==0:
        max_so=2
        n//=2
    for i in range(3, int(math.sqrt(n)) +1, 2):
        while n%i==0:
            max_so=i
            n//=i
    if n>2:
        max_so=n
    return max_so
n= int(input())
print(uocnguyento_MAX(n))
