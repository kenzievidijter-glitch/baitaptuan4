#W4A13
#[ClosePairNumber]
#Hai số nguyên dương tạo thành một cặp số thân thiết khi chúng tuân theo quy luật:
#Số này bằng tổng tất cả các ước của số kia (trừ chính nó) và ngược lại.
#Nhập hai số từ bàn phím và kiểm tra xem chúng có phải là cặp số thân thiết không.
#Nếu có, in ra màn hình "true", ngược lại, in ra "false"
a,b= map(int,input().split())

total_a=0
for i in range (1,a):
    if a%i==0:
        total_a+=i

total_b=0
for i in range (1,b):
    if b%i==0:
        total_b+=i  

if total_a==b and total_b  ==a:
    print("true")
else:    
    print("false")
    