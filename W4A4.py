#W4A4
#.[CountingDigits]
#Viết chương trình nhập vào một số nguyên n và in ra màn hình số chữ số (trừ dấu)
#của số đó. Không dùng kiểu dữ liệu string.
def demchuso(n):
    count=0
    if n<0:
        n=-n
    while n>0:
        n=n//10
        count+=1
    return count
n= int(input())
print(demchuso(n))
