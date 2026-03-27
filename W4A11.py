#W4A11
#[EvenDivisors]
#Viết chương trình đếm số lượng ước số chẵn của số nguyên dương n với n < 10^6
def dem_uoc_chan(n):
    count=0
    for i in range(1,n+1):
        if n%i==0 and i%2==0:
            count+=1
    return count
n=int(input())
print(dem_uoc_chan(n))
