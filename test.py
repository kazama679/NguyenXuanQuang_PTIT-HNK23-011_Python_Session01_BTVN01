import this
FIRSTNUMBER = 10
Numberfloat = 3.6  # kieu float
userName = "NXQ"
isBoolean = False
age = 20
print(isBoolean)

# nối chuỗi
print(f"tôi tên là: {userName} năm nay tôi {age} tuổi")

# ép kiểu
print(str(123))  # chuyển số về string

# kiểm tra kiểu dữ liệu của một biến
print(f"Kiểu dữ liệu của biến FIRSTNUMBER là: {type(FIRSTNUMBER)}")

#  nhập dữ liệu từ bàn phím
# number = input("nhập bất kì: ")
# print(number)

# print(f"kiểu {number} + {number} = {int(number)+int(number)}")

#  biến
a = 10
print(f"địa chỉ a trước : {id(a)}")

b = a
a = 20
print(f"địa chỉ a sau : {id(a)}")
print(f"địa chỉ b trc : {id(b)}")

b = a
print(f"địa chỉ của biến a trong bộ nhớ: {id(a)} {id(b)}")  # có giống nhau


if 5 > 2:
    print("đúng")
else:
    print("sai")
x
