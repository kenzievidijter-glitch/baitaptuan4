#W4A1
#[SumOfNumBers]
#Viết chương trình Python sử dụng một trong 2 loại vòng lặp for hoặc while để
#tính tống các số nguyên từ 1 đến n. (n <= 1000) 

n = int(input())
if n <=1000:
    sum=0
    for i in range(1,n+1):
        sum+=i
    print(sum)
