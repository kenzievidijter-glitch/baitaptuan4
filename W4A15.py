#W4A15
#[ChickenAndDog]
#"Vừa gà vừa chó,
#Bó lại cho tròn,
#Ba mươi sáu con,
#Một trăm chân chẵn"
#Từ bài toán dân gian trên, mở rộng thành chương trình nhận đầu vào là tổng số
#con và tổng số chân của gà và chó. Nếu tìm được số phù hợp, in ra số lượng gà và
#số lượng chó. Ngược lại, in ra "invalid"
total_animals, total_legs = map(int, input().split())
x= (total_legs-2*total_animals)/2
y= total_animals-x
if x>=0 and y>=0 and x==int(x) and y==int(y):
    print(int(x), int(y))
else:    
    print("invalid")