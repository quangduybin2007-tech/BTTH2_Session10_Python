# Khởi tạo danh sách phát nhạc ban đầu trống
playlist = []

while True:
    print("\n============== MUSIC PLAYLIST MANAGEMENT ==============")
    print("[1] Thêm bài hát vào danh sách phát")
    print("[2] Xem danh sách phát")
    print("[3] Xóa bài hát khỏi danh sách")
    print("[4] Sắp xếp và Trích xuất danh sách")
    print("[5] Thoát chương trình")
    print("=======================================================")
    
    luachon_chinh = input("Mời bạn chọn chức năng (1-5): ").strip()
    
    match luachon_chinh:
        # ---------------------------------------------------------------------
        # CHỨC NĂNG 1: THÊM BÀI HÁT
        # ---------------------------------------------------------------------
        case "1":
            ten_nhap = input("Nhập tên bài hát muốn thêm: ").strip()
            if not ten_nhap:
                print("❌ Tên bài hát không được để trống!")
                continue
                
            print("\n--- Hình thức thêm ---")
            print("1. Thêm vào cuối danh sách")
            print("2. Chèn vào vị trí cụ thể")
            luachon_phu = input("Chọn hình thức (1-2): ").strip()
            
            match luachon_phu:
                case "1":
                    playlist.append(ten_nhap)
                    print(f"🎵 Đã thêm thành công bài hát '{ten_nhap}' vào cuối danh sách.")
                    print(f"👉 Số lượng bài hát hiện tại: {len(playlist)}")
                case "2":
                    vi_tri_str = input(f"Nhập số thứ tự muốn chèn (1 đến {len(playlist) + 1}): ").strip()
                    
                    # Bẫy 4: Kiểm tra nhập số nguyên
                    if not vi_tri_str.isdigit():
                        print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
                        continue
                        
                    vi_tri = int(vi_tri_str)
                    # Bẫy 3: Kiểm tra vị trí vượt quá giới hạn
                    if vi_tri < 1 or vi_tri > len(playlist) + 1:
                        print("❌ Lỗi: Vị trí không hợp lệ.")
                    else:
                        playlist.insert(vi_tri - 1, ten_nhap)
                        print(f"🎵 Chèn thành công bài hát '{ten_nhap}' vào vị trí số {vi_tri}.")
                        print(f"👉 Số lượng bài hát hiện tại: {len(playlist)}")
                case _:
                    print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")

        # ---------------------------------------------------------------------
        # CHỨC NĂNG 2: XEM DANH SÁCH PHÁT
        # ---------------------------------------------------------------------
        case "2":
            # Bẫy 1: Thao tác với danh sách rỗng
            if len(playlist) == 0:
                print("📭 Danh sách phát hiện đang trống!")
                continue
                
            print("\n--- DANH SÁCH PHÁT CỦA BẠN ---")
            # Sử dụng enumerate để hiển thị số thứ tự bắt đầu từ 1
            for stt, bai_hat in enumerate(playlist, start=1):
                print(f"{stt}. {bai_hat}")
            print("------------------------------")

        # ---------------------------------------------------------------------
        # CHỨC NĂNG 3: XÓA BÀI HÁT KHỎI DANH SÁCH
        # ---------------------------------------------------------------------
        case "3":
            # Bẫy 1: Thao tác với danh sách rỗng
            if len(playlist) == 0:
                print("📭 Danh sách phát hiện đang trống!")
                continue
                
            print("\n--- Hình thức xóa ---")
            print("1. Xóa theo tên bài hát")
            print("2. Xóa theo số thứ tự (vị trí)")
            luachon_phu = input("Chọn hình thức (1-2): ").strip()
            
            match luachon_phu:
                case "1":
                    ten_can_xoa = input("Nhập chính xác tên bài hát cần xóa: ").strip()
                    
                    # Bẫy 2: Xóa bài hát không tồn tại (Phân biệt chữ hoa/chữ thường)
                    if ten_can_xoa in playlist:
                        playlist.remove(ten_can_xoa)
                        print(f"🗑️ Đã xóa bài hát [{ten_can_xoa}] khỏi danh sách.")
                    else:
                        print("❌ Không tìm thấy bài hát trong danh sách phát.")
                case "2":
                    vi_tri_str = input(f"Nhập số thứ tự bài hát muốn xóa (1 đến {len(playlist)}): ").strip()
                    
                    # Bẫy 4: Kiểm tra số nguyên
                    if not vi_tri_str.isdigit():
                        print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")
                        continue
                        
                    vi_tri = int(vi_tri_str)
                    # Bẫy 3: Kiểm tra vị trí vượt quá giới hạn
                    if vi_tri < 1 or vi_tri > len(playlist):
                        print("❌ Lỗi: Vị trí không hợp lệ.")
                    else:
                        # Dùng .pop() để xóa theo index (vị trí người dùng nhập giảm đi 1)
                        bai_da_xoa = playlist.pop(vi_tri - 1)
                        print(f"🗑️ Đã xóa bài hát [{bai_da_xoa}] khỏi danh sách.")
                case _:
                    print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")

        # ---------------------------------------------------------------------
        # CHỨC NĂNG 4: SẮP XẾP VÀ TRÍCH XUẤT DANH SÁCH
        # ---------------------------------------------------------------------
        case "4":
            # Bẫy 1: Thao tác với danh sách rỗng
            if len(playlist) == 0:
                print("📭 Danh sách phát hiện đang trống!")
                continue
                
            print("\n--- Sắp xếp & Trích xuất ---")
            print("1. Sắp xếp danh sách theo bảng chữ cái (A-Z)")
            print("2. Nghe thử 3 bài hát đầu tiên")
            luachon_phu = input("Chọn hình thức (1-2): ").strip()
            
            match luachon_phu:
                case "1":
                    playlist.sort()
                    print("🔀 Đã sắp xếp lại danh sách phát theo thứ tự bảng chữ cái từ A-Z.")
                case "2":
                    print("\n--- ĐANG NGHE THỬ 3 BÀI HÁT ĐẦU TIÊN ---")
                    # Sử dụng kỹ thuật Slicing [:3] để lấy tối đa 3 phần tử đầu tiên mà không làm lỗi ứng dụng nếu list có ít hơn 3 phần tử
                    nghe_thu = playlist[:3]
                    for stt, bai_hat in enumerate(nghe_thu, start=1):
                        print(f"🎧 [Đang phát {stt}] - {bai_hat}")
                case _:
                    print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")

        # ---------------------------------------------------------------------
        # CHỨC NĂNG 5: THOÁT CHƯƠNG TRÌNH
        # ---------------------------------------------------------------------
        case "5":
            print("\n👋 Cảm ơn bạn đã sử dụng dịch vụ. Tạm biệt!")
            break
            
        # ---------------------------------------------------------------------
        # BẪY 4: NHẬP LỰA CHỌN MENU CHÍNH KHÔNG HỢP LỆ
        # ---------------------------------------------------------------------
        case _:
            print("❌ Lựa chọn không hợp lệ, vui lòng nhập số nguyên!")