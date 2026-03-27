#W4A8
#ReverseAddPalindrome]
#Nhập số nguyên dương n. Lặp lại phép toán n = n + reverse(n) cho đến khi n là số
#đối xứng (palindrome). In ra số bước và giá trị palindrome thu được. 

def reverse_and_palindrome():
    # Bỏ chữ "Nhap n: " đi để hệ thống chấm không bị nhầm
    n = int(input())
    steps = 0

    while str(n) != str(n)[::-1]:
        reverse_n = int(str(n)[::-1])
        n += reverse_n
        steps += 1
        
    print(steps, n)

reverse_and_palindrome()