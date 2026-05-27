while True:
    print("\n===== MENU =====")
    print("1. Nhập dữ liệu và xem báo cáo thống kê")
    print("2. Hiển thị hướng dẫn sử dụng")
    print("3. Thoát chương trình")

    lua_chon = input("Nhập lựa chọn của bạn: ")

    if lua_chon == "1":
        so_chi_nhanh = int(input("Nhập số lượng chi nhánh: "))

        max_hoc_vien = 0
        chi_nhanh_max = 0

        for chi_nhanh in range(1, so_chi_nhanh + 1):
            print(f"\n--- Chi nhánh {chi_nhanh} ---")

            so_lop = int(input("Nhập số lớp học: "))

            tong_hoc_vien = 0
            lop_duoi_10 = []

            for lop in range(1, so_lop + 1):

                while True:
                    so_hoc_vien = int(
                        input(f"Nhập số học viên lớp {lop}: ")
                    )

                    if so_hoc_vien < 0:
                        print("Số học viên không hợp lệ. Vui lòng nhập lại.")
                    else:
                        break

                tong_hoc_vien += so_hoc_vien

                if so_hoc_vien < 10:
                    lop_duoi_10.append(lop)

            print(f"Tổng số học viên: {tong_hoc_vien}")

            if tong_hoc_vien > max_hoc_vien:
                max_hoc_vien = tong_hoc_vien
                chi_nhanh_max = chi_nhanh

            if len(lop_duoi_10) == 0:
                print("Không có lớp nào dưới 10 học viên")
            else:
                print("Các lớp dưới 10 học viên:")

                for lop in lop_duoi_10:
                    print(f"Lớp {lop}")

        print(
            f"\nChi nhánh có tổng số học viên cao nhất: Chi nhánh {chi_nhanh_max}"
        )

    elif lua_chon == "2":
        print("\n===== HƯỚNG DẪN SỬ DỤNG =====")
        print("1. Chọn chức năng từ menu.")
        print("2. Nhập số lượng chi nhánh.")
        print("3. Nhập số lớp của từng chi nhánh.")
        print("4. Nhập số học viên của từng lớp.")
        print("5. Hệ thống sẽ tự động thống kê.")

    elif lua_chon == "3":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại.")