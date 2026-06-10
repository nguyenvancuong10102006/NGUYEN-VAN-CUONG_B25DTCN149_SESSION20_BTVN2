# Khi xử lý bản ghi của SofM, tuple chỉ có 2 phần tử (Tên, Số trận nhưng code lại truy cập p[2]. Do không tồn tại phần tử thứ 3 nên Python báo lỗi IndexError với levi tuple có đủ 3 phần tử nên p[2] chạy được
# sửa SofM thành ("SofM", 150, 2800) chương trình sẽ chạy tiếp đến Optimus dòng int(r), Python cố ép "N/A" thành số nguyên gây lỗi ValueError: invalid literal for int() with base 10 N/Asửa SofM thành ("SofM", 150, 2800)
# Kỹ năng Debug với print("Đang xử lý:", p)  
# Lệnh này giúp bạn biết chương trình đang xử lý bản ghi nào trước khi sập. Nhờ đó dễ dàng xác định dữ liệu gây lỗi như là thấy đang xử lý "SofM" thì biết lỗi do thiếu MMR

# tên biến ds, p, t, m, r, b  
# Đây là tên biến ngắn, khó hiểu. Theo Clean Code nên đổi thành:
# player_records (thay cho ds)
#record (thay cho p)
# name (thay cho t)
# matches (thay cho m)
#mmr (thay cho r)
# bonus (thay cho b)

data = [
    ("Levi", 120, 2500),
    ("SofM", 150),
    ("Optimus", 100, "N/A")
]

def calculate_bonus(matches, mmr):
    return (matches * 10) + (mmr * 0.5)

def process_bonus(player_records):
    print("--- BẢNG TÍNH THƯỞNG RP ---")
    for record in player_records:
        try:
            name = record[0]
            matches = record[1]
            mmr = record[2]

            bonus = calculate_bonus(matches, int(mmr))
            print(f"Tuyển thủ {name} nhận được {bonus:.1f} RP")

        except IndexError:
            print(f"Tuyển thủ {record[0]}: Lỗi - Hồ sơ bị thiếu thông tin!")
            continue
        except ValueError:
            print(f"Tuyển thủ {record[0]}: Lỗi - Dữ liệu MMR không hợp lệ!")
            continue
    print("--- HOÀN TẤT ---")

process_bonus(data)
