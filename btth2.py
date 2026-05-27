total_money = 0
over_target = 0

for i in range(1, 8):
    daily_money = int(input(f"Nhap vao so tien ngay thu {i}: "))

    if daily_money >= 5000000:
        over_target += 1

    total_money += daily_money

print("Tong doanh thu ca tuan:", total_money,"Vnd")
print(f"Doanh thu trung bình 1 ngày: {(total_money / 7):.2f} Vnd")
print("Số ngày doanh thu vượt 5000000:", over_target,"Ngày")