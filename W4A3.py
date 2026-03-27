#W4A3
#[Factorial]
#Viết chương trình tính giai thừa của một số nguyên n cho trước (n!=1×2×…×n)
#với 0 < n < 100
def giaithua(n):
    if n== 1:
        return 1
    else:
        return n * giaithua(n - 1)
n = int(input("Nhập một số nguyên n (0 < n < 100): "))
print(f"Giai thừa của {n} là: {giaithua(n)}")
    