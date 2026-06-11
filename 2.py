# Dữ liệu từ API
player_records = [("Levi", 120, 2500), ("SofM", 150), ("Optimus", 100, "N/A")]


# Hàm tính thưởng
def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)


# Hàm xử lý
def process_bonus(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")

    for record in player_records:

        try:
            name = record[0]
            matches = record[1]
            mmr = record[2]

            bonus = calculate_bonus(matches, int(mmr))

            print(f"{name}: Nhận được {bonus} RP")

        except IndexError:
            name = record[0]
            print(f"{name}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue

        except ValueError:
            name = record[0]
            print(f"{name}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue


# Chạy chương trình
process_bonus(player_records)


# dòng  IndexError: tuple index out of range ở dòng r = p[2]. bị xập khi chạy tới sofm vì tại phần thông tin của sofm thì k có vị trí index = 2
# khi thêm 2800 cho sofm thì sập ở dòng tính toán tiền thưởng và in ra lõi ValueError: invalid literal for int() with base 10: 'N/A' . sập vì ở optimus ở index
# bằng 2 thì dữ liệu đang bị lỗi k thể ép về int để tính toán nên gây ra lỗi
# nếu thêm dòng print ngay dưới vòng for sẽ dễ dàng cho mình biết đang xử lý dữ liệu của ai và bị lỗi ở của ai
# Cách đặt tên biến k có ý nghĩa , người dùng đọc lại sẽ k hiểu nên đổi thành tên đầy đủ và sử dụng dạng sanck_case
