# ===================== NHẬP THÔNG TIN ===================
sender_name_default = input("Nhập tên người gửi: ")
sender_phone_default = input("Nhập số điện thoại người gửi: ")
pickup_address_default = input("Nhập địa chỉ lấy hàng: ")
receiver_name_default = input("Nhập tên người nhận: ")
receiver_phone_default = input("Nhập số điện thoại người nhận: ")
delivery_address_default = input("Nhập địa chỉ giao hàng: ")
note_default = input("Nhập ghi chú giao hàng: ")
# =======================================================


# ================= Chuẩn hóa thông tin cơ bản ===========
sender_name_final = sender_name_default.strip().title()
receiver_name_final = receiver_name_default.strip().title()
sender_phone_final = sender_phone_default.strip()
receiver_phone_final = receiver_phone_default.strip()
note_final = note_default.strip()
length_note = len(note_final)

pickup_address_final = pickup_address_default.strip()
while "  " in pickup_address_final:
    pickup_address_final = pickup_address_final.replace("  ", " ")

delivery_address_final = delivery_address_default.strip()
while "  " in delivery_address_final:
    delivery_address_final = delivery_address_final.replace("  ", " ")
# =======================================================


# ============= PHẦN ĐẾM SỐ TỪ GHI CHÚ =================
count_word_note_str = note_final
while "  " in count_word_note_str:
    count_word_note_str = count_word_note_str.replace("  ", " ")
# =======================================================


# ============= PHẦN KIỂM TRA DỮ LIỆU ĐẦU VÀO ==========
input_valid = True

if sender_name_final == "":
    print("Tên người gửi không được bỏ trống")
    input_valid = False

if sender_phone_final == "":
    print("Số điện thoại người gửi không được bỏ trống")
    input_valid = False

if pickup_address_final == "":
    print("Địa chỉ lấy hàng không được bỏ trống")
    input_valid = False

if receiver_name_final == "":
    print("Tên người nhận không được bỏ trống")
    input_valid = False

if receiver_phone_final == "":
    print("Số điện thoại người nhận không được bỏ trống")
    input_valid = False

if delivery_address_final == "":
    print("Địa chỉ giao hàng không được bỏ trống")
    input_valid = False

if note_final == "":
    print("Ghi chú giao hàng không được bỏ trống")
    input_valid = False
# =======================================================


def show_result():
    print("\n---------------------- KẾT QUẢ ----------------------")
    print(f"   Tên người gửi: {sender_name_final}")
    print(f"   Tên người nhận: {receiver_name_final}")
    print(f"   Địa chỉ lấy hàng: {pickup_address_final}")
    print(f"   Địa chỉ giao hàng: {delivery_address_final}")
    print(f"   Ghi chú giao hàng: {note_final}")
    print(f"   Độ dài ghi chú: {length_note}")
    print(f"   Số lượng từ trong ghi chú: {len(count_word_note_str.split())}")
    print(f"   Ghi chú (Chữ Thường): {note_final.lower()}")
    print(f"   Ghi chú (Chữ Hoa): {note_final.upper()}")
    print("-----------------------------------------------------\n")


if input_valid:
    show_result()


while True:
    print("+" + "-"*60 + "+")
    print(f"|{'HỆ THỐNG QUẢN LÝ ĐƠN GIAO HÀNG GRABEXPRESS':^60}|")
    print("+" + "-"*60 + "+")
    print(f"|{'    1. Nhập dữ liệu đơn hàng và xem báo cáo thống kê':<60}|")
    print(f"|{'    2. Chuẩn hóa mã đơn hàng':<60}|")
    print(f"|{'    3. Ẩn số điện thoại khách hàng':<60}|")
    print(f"|{'    4. Tìm kiếm và thay thế từ khóa trong ghi chú':<60}|")
    print(f"|{'    5. Thoát chương trình':<60}|")
    print("+" + "-"*60 + "+" + "\n")

    user_choose_str = input("Nhập lựa chọn của bạn: ")

    # Bẫy 6: không phải số
    if not user_choose_str.isdigit():
        print("Sai định dạng. Vui lòng nhập lại!\n")
        continue
    else:
        user_choose_int = int(user_choose_str)

    # Bẫy 5: ngoài khoảng 1-5
    if user_choose_int < 1 or user_choose_int > 5:
        print("Lựa chọn không hợp lệ. Vui lòng chọn lại!\n")
        continue

    match user_choose_int:
        case 1:
            # ===================== NHẬP THÔNG TIN ===================
            sender_name_default = input("Nhập tên người gửi: ")
            sender_phone_default = input("Nhập số điện thoại người gửi: ")
            pickup_address_default = input("Nhập địa chỉ lấy hàng: ")
            receiver_name_default = input("Nhập tên người nhận: ")
            receiver_phone_default = input("Nhập số điện thoại người nhận: ")
            delivery_address_default = input("Nhập địa chỉ giao hàng: ")
            note_default = input("Nhập ghi chú giao hàng: ")
            # =======================================================


            # ================= Chuẩn hóa thông tin cơ bản ===========
            sender_name_final = sender_name_default.strip().title()
            receiver_name_final = receiver_name_default.strip().title()
            sender_phone_final = sender_phone_default.strip()
            receiver_phone_final = receiver_phone_default.strip()
            note_final = note_default.strip()
            length_note = len(note_final)

            pickup_address_final = pickup_address_default.strip()
            while "  " in pickup_address_final:
                pickup_address_final = pickup_address_final.replace("  ", " ")

            delivery_address_final = delivery_address_default.strip()
            while "  " in delivery_address_final:
                delivery_address_final = delivery_address_final.replace("  ", " ")
            # =======================================================


            # ============= PHẦN ĐẾM SỐ TỪ GHI CHÚ =================
            count_word_note_str = note_final
            while "  " in count_word_note_str:
                count_word_note_str = count_word_note_str.replace("  ", " ")
            # =======================================================


            # ============= PHẦN KIỂM TRA DỮ LIỆU ĐẦU VÀO ==========
            input_valid = True

            if sender_name_final == "":
                print("Tên người gửi không được bỏ trống")
                input_valid = False

            if sender_phone_final == "":
                print("Số điện thoại người gửi không được bỏ trống")
                input_valid = False

            if pickup_address_final == "":
                print("Địa chỉ lấy hàng không được bỏ trống")
                input_valid = False

            if receiver_name_final == "":
                print("Tên người nhận không được bỏ trống")
                input_valid = False

            if receiver_phone_final == "":
                print("Số điện thoại người nhận không được bỏ trống")
                input_valid = False

            if delivery_address_final == "":
                print("Địa chỉ giao hàng không được bỏ trống")
                input_valid = False

            if note_final == "":
                print("Ghi chú giao hàng không được bỏ trống")
                input_valid = False
            # =======================================================

            if input_valid:
                show_result()

        case 2:
            order_code_default = input("Nhập mã đơn hàng: ")
            print(f"Mã đơn hàng ban đầu: {order_code_default}")

            # B1: strip() → B2: upper() → B3: thay khoảng trắng bằng - → B4: thêm "GRAB-"
            order_code_final = order_code_default.strip().upper()
            while "  " in order_code_final:
                order_code_final = order_code_final.replace("  ", " ")
            order_code_final = order_code_final.replace(" ", "-")

            if not order_code_final.startswith("GRAB-"):
                order_code_final = "GRAB-" + order_code_final

            print(f"Mã đơn hàng sau khi chuẩn hóa: {order_code_final}")

        case 3:
            # ===== Kiểm tra SĐT người gửi =====
            if sender_phone_final == "":
                print("Số điện thoại người gửi không được bỏ trống")

            elif not sender_phone_final.isdigit():
                print("Số điện thoại người gửi không hợp lệ")

            elif len(sender_phone_final) != 10:
                print("Số điện thoại người gửi không hợp lệ: Số điện thoại phải có đúng 10 ký tự")

            else:
                # Hiển thị 3 số đầu + ***** + 2 số cuối
                sender_phone_hidden = sender_phone_final[:3] + "*" * 5 + sender_phone_final[-2:]
                print(f"SĐT người gửi: {sender_phone_hidden}")

            # ===== Kiểm tra SĐT người nhận =====
            if receiver_phone_final == "":
                print("Số điện thoại người nhận không được bỏ trống")

            elif not receiver_phone_final.isdigit():
                print("Số điện thoại người nhận không hợp lệ")

            elif len(receiver_phone_final) != 10:
                print("Số điện thoại người nhận không hợp lệ: Số điện thoại phải có đúng 10 ký tự")

            else:
                receiver_phone_hidden = receiver_phone_final[:3] + "*" * 5 + receiver_phone_final[-2:]
                print(f"SĐT người nhận: {receiver_phone_hidden}")

        case 4:
            # Bẫy 4: chưa có ghi chú
            if note_final == "":
                print("Chưa có ghi chú giao hàng để tìm kiếm")
            else:
                search_value = input("Nhập từ khóa cần tìm: ")

                found_index = note_final.find(search_value)
                if found_index != -1:
                    replace_value = input("Nhập từ khóa thay thế: ")
                    count = note_final.count(search_value)

                    note_final = note_final.replace(search_value, replace_value)

                    print(f"Số lần xuất hiện của từ khóa: {count}")
                    print(f"Ghi chú đơn hàng sau khi thay thế: {note_final}")
                else:
                    print(f"Không tìm thấy từ khóa '{search_value}' trong ghi chú!")

        case 5:
            print("Thoát chương trình!")
            break