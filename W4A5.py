#Hãy viết một chương trình nhận vào một số nguyên dương n và một dãy gồm n số
#nguyên. Nếu n số nguyên đó có số 42 thì in ra màn hình dòng chữ "I′ve found the
#meaning of life!", ngược lại in ra dòng chữ "It′s a joke!".
n= int(input())
a= list(map(int, input().split()))
if len(a)==n:
    if 42 in a:
        print("I′ve found the meaning of life!")
    else:
        print("It′s a joke!")
else:
    print("Nhap sai so luong so nguyen")
          