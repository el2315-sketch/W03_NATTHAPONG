# เรียงลำดับ
score = [15,19,63,8,76,88,39,88,88] #ต้นฉบับ

# เรียงค่าจากน้อยไปมาก
score_copy = score.copy()
score_copy.sort()
# print(score_copy)

# การหาตำแหน่งของค่าที่ต้องการ
# if 76 in score_copy:
#     position = score_copy.index(76)
#     print(score_copy)
#     print("ตำแหน่งอยู่ที่ index = ", position)

# การนับจำนวนซ้ำ
count_88 = score_copy.count(88)
# print(count_88)

numbers = [1,2,3,4,5,6,7,8,9]
num_copy = numbers.copy()

numbers.reverse()
num_copy.sort(reverse=True)

print(id(numbers))
print(id(num_copy))