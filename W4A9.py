#W4A9
#[PerfectSquaresDistinctDigits]
#Nhập vào số nguyên dương n. In ra tất cả các số chính phương ≤ n có các chữ số
#đôi một khác nhau (in theo thứ tự tăng dần, cùng hàng, cách nhau bởi một dấu
#cách). Nếu không có, in ra (no number).
n= int(input())
result=0
i=0
while i*i<=n:
    sq=i*i
    chuoi=str(sq)
    if len(chuoi)==len(set(chuoi)):
        print(sq, end=" ")
        result+=1
    i+=1
if result==0:
    print("no number")