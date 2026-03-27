#W4A2
#[PrimeNumber]
#VIết chương trình nhập vào một số tới khi được một số nguyên dương thì thôi.
#Kiểm tra số này có phải là số nguyên tố hay không?
n= int(input())
while n<=0:
    n= int(input())
if n<2:
    print("Khong phai so nguyen to")
else:
    for i in range(2,n):
        if n%i==0:
            print("Khong phai so nguyen to")
            break
    else:
        print("La so nguyen to")
