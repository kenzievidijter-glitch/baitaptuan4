#W4A6
#"[SumPrimesInRange]
#Nhập hai số nguyên dương a, b (a ≤ b). Hãy tính tổng các số nguyên tố trong đoạn
#[a, b]. Mỗi dòng là một bộ test (a b)."
a,b= map(int, input().split())
tong=0
for i in range(a,b+1):
    if i > 1:
        for j in range(2, i):
            if (i % j) == 0:
                break
        else:
            tong += i
print(tong)
