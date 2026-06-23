# string Method
call_sign = "   Bravo   "
massage = "EMERGENCY RADIO" 

# การจัดการ White Space
clean_call_sign = call_sign.strip()  # ลบ White Space ด้านหน้าและด้านหลัง
print(clean_call_sign)  # Output: "Bravo"

# การเปลี่ยนตัวพิมพ์
upper_call_sign = call_sign.upper()  # เปลี่ยนเป็นตัวพิมพ์ใหญ่
lower_massage = massage.lower()  # เปลี่ยนเป็นตัวพิมพ์เล็ก
print(upper_call_sign)  # Output: "   BRAVO   "
print(lower_massage)  # Output: "emergency radio"

# ตรวจสอบข้อมูล
if "emergency" in lower_massage:
    print("มีข้อความอยู่")  # Output: The message contains 'EMERGENCY'.     