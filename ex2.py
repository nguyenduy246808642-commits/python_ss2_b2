# toán tử đang bị sử dụng sai là toán tử or
# Yêu cầu là phải cả 2 điều kiện phải thỏa mãn thì mưới có thể hiến máu nhưng or sẽ chỉ lấy 1 trong 2 nếu đúng
# khi nào and trả về true : khi cả 2 đk đều đúng
# khi nao or trả về true: khi 1 trong 2 đúng

# Sửa code
print(" -- BLOOD DONOR SCREENING SYSTEM -- ")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))

# Hệ thống kiểm tra diều kiện hiến máu
if donor_age >= 18 and donor_weight >50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")
