import random
lucky_num = random.randint(1, 100)

print(lucky_num)

check_correct = False

for i in range(1, 6):

    input_num = int(input(f'Lượt đoán {i} - Nhập vào số của bạn: '))

    if input_num == lucky_num:
        check_correct = True
        break;
    elif input_num < lucky_num:
        print('=> Gợi ý: Số của bạn nhỏ hơn mã số may mắn!')
    elif input_num > lucky_num:
        print('=> Gợi ý: Số của bạn lớn hơn mã số may mắn!')

if check_correct == False:
    print('=> Bạn đã hết lượt đoán! Chúc may mắn lần sau!')
else:
    print('=> Chúc mừng! Bạn đẫ đoán chính xác số may mắn!')

print('--- TRÒ CHƠI KẾT THÚC ---')