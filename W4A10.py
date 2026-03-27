#W4A10
#"[LongestCollatzUpToN]
#Nhập vào số nguyên dương n. Tìm số x trong [1, n] có độ dài dãy Collatz lớn nhất
#và in ra x cùng độ dài dãy tương ứng (x L). Nếu có nhiều số cùng độ dài, chọn số
#nhỏ nhất."

n = int(input())

max_len = 0  
best_x = 1   

for i in range(1, n + 1):
    
   
    k = i  # Tạo biến k để thao tác, giữ nguyên giá trị gốc của i
    current_len = 1  # Chiều dài bắt đầu đếm từ 1 (tính cả chính nó)
    
    while k > 1:
        if k % 2 == 0:     
            k = k // 2
        else:              
            k = 3 * k + 1
        current_len += 1   
  
    if current_len > max_len:
        max_len = current_len
        best_x = i

print(f"{best_x} {max_len}")