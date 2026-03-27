#W4A12
#[Interest]
#Một người có tài khoản tiết kiệm ở ngân hàng và gửi vào X đồng với lãi suất là
#0.7% mỗi tháng. Viết chương trình tính số tiền sau N tháng người ấy rút được (cả
#gốc và lãi, bỏ qua phần lẻ thập phân).
X = int(input())
N = int(input())
tien= X*(1+0.007)**N
print(int(tien))
