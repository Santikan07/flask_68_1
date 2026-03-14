import math

# 1. ฟังก์ชันพื้นที่สี่เหลี่ยมผืนผ้า
def area_rectangle(width, length):
    return width * length

# 2. ฟังก์ชันพื้นที่สี่เหลี่ยมคางหมู
def area_trapezoid(base1, base2, height):
    return 0.5 * (base1 + base2) * height

# 3. ฟังก์ชันพื้นที่สามเหลี่ยมด้านเท่า
def area_equilateral_triangle(side):
    # ใช้ math.sqrt(3) เพื่อความแม่นยำของค่าสแควรูท
    return (math.sqrt(3) / 4) * (side ** 2)
# ทดสอบคำนวณสี่เหลี่ยมผืนผ้า (กว้าง 5 ยาว 10)
rect = area_rectangle(5, 10)
print(f"พื้นที่สี่เหลี่ยมผืนผ้า: {rect} ตารางหน่วย")

# ทดสอบคำนวณสี่เหลี่ยมคางหมู (ด้านคู่ขนาน 6 กับ 8, สูง 5)
trap = area_trapezoid(6, 8, 5)
print(f"พื้นที่สี่เหลี่ยมคางหมู: {trap} ตารางหน่วย")

# ทดสอบคำนวณสามเหลี่ยมด้านเท่า (ด้านยาวด้านละ 4)
tri = area_equilateral_triangle(4)
print(f"พื้นที่สามเหลี่ยมด้านเท่า: {tri:.2f} ตารางหน่วย")