account_name = ""
video_title = ""
video_description = ""
hashtags_list = []

while True:
    print("\n+===================================================+")
    print("|        HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK           |")
    print("+===================================================+")
    print("|   1. Nhập và phân tích thông tin video            |")
    print("|   2. Chuẩn hóa tên tài khoản                      |")
    print("|   3. Kiểm tra tính hợp lệ của hashtag             |")
    print("|   4. Tìm kiếm và thay thế từ khóa trong mô tả     |")
    print("|   5. Thoát chương trình                           |")
    print("+===================================================+")
    
    user_choice = input("> Mời bạn chọn chức năng (1-5): ")

    if user_choice == "1":
        print("\n--- NHẬP THÔNG TIN VIDEO MỚI ---")
        raw_account = input("Nhập tên tài khoản người đăng: ")
        
        if raw_account.strip() == "":
            print("-> Tên tài khoản không được rỗng")
            continue
            
        raw_title = input("Nhập tiêu đề video: ")
        raw_description = input("Nhập mô tả video: ")
        
        if raw_description.strip() == "":
            print("-> Mô tả video không được rỗng")
            continue
            
        raw_hashtags = input("Nhập danh sách hashtag (cách nhau bởi dấu phẩy): ")

        account_name = raw_account.strip()
        video_title = raw_title.strip()
        video_description = raw_description.strip()
        
        hashtags_list = []
        if raw_hashtags.strip() != "":
            raw_tags_split = raw_hashtags.split(",")
            for tag in raw_tags_split:
                clean_tag = tag.strip()
                if clean_tag != "":
                    hashtags_list.append(clean_tag)

        title_title_case = video_title.title()
        desc_length = len(video_description)
        desc_words_count = len(video_description.split())
        desc_lower = video_description.lower()
        desc_upper = video_description.upper()
        
        print("\n================ BÁO CÁO THỐNG KÊ VIDEO ================")
        print(f"1. Tên tài khoản làm sạch: {account_name}")
        print(f"2. Tiêu đề chuẩn hóa (Title Case): {title_title_case}")
        print(f"3. Mô tả làm sạch: {video_description}")
        print(f"4. Độ dài mô tả video: {desc_length} ký tự")
        print(f"5. Số lượng từ trong mô tả: {desc_words_count} từ")
        print(f"6. Danh sách hashtag hiện tại: {hashtags_list}")
        print(f"7. Số lượng hashtag: {len(hashtags_list)}")
        print(f"8. Mô tả dạng CHỮ THƯỜNG: {desc_lower}")
        print(f"9. Mô tả dạng CHỮ HOA: {desc_upper}")
        print("========================================================")

    elif user_choice == "2":
        if account_name == "":
            print("\n[!] Hệ thống chưa có dữ liệu. Vui lòng chạy Chức năng 1 trước!")
            continue
            
        normalized_account = f"@{account_name.lower()}"
        
        print("\n--- CHUẨN HÓA TÊN TÀI KHOẢN TIKTOK ---")
        print(f"Tên tài khoản ban đầu: \"{account_name}\"")
        print(f"Tên tài khoản sau khi được chuẩn hoá: \"{normalized_account}\"")

    elif user_choice == "3":
        print("\n--- KIỂM TRA HASHTAG MỚI ---")
        input_hashtag = input("Nhập một hashtag cần kiểm tra: ")
        
        is_valid = True
        error_reason = ""
        
        if input_hashtag == "":
            is_valid = False
            error_reason = "Hashtag không được rỗng"
            
        elif not input_hashtag.startswith("#"):
            is_valid = False
            error_reason = "Hashtag phải bắt đầu bằng ký tự #"
            
        elif " " in input_hashtag:
            is_valid = False
            error_reason = "Hashtag không được chứa khoảng trắng"
            
        elif len(input_hashtag) < 2:
            is_valid = False
            error_reason = "Hashtag phải có ít nhất 2 ký tự, bao gồm cả ký tự #"
            
        else:
            allowed_body = input_hashtag[1:]
            for char in allowed_body:
                if not (char.isalnum() or char == "_"):
                    is_valid = False
                    error_reason = "Hashtag chỉ nên sử dụng chữ cái, chữ số hoặc dấu gạch dưới sau ký tự #"
                    break

        if is_valid:
            print("-> Hashtag hợp lệ")
            hashtags_list.append(input_hashtag)
            print(f"Hệ thống đã cập nhật danh sách hashtag mới: {hashtags_list}")
        else:
            print(f"-> Thao tác thất bại. Lý do: {error_reason}")

    elif user_choice == "4":
        if video_description == "":
            print("\n[!] Hệ thống chưa có dữ liệu mô tả. Vui lòng chạy Chức năng 1 trước!")
            continue
            
        print("\n--- TÌM KIẾM VÀ THAY THẾ TỪ KHÓA ---")
        search_keyword = input("Nhập từ khóa cần tìm: ")
        replace_keyword = input("Nhập từ khóa thay thế: ")

        if search_keyword in video_description:
            occurrences = video_description.count(search_keyword)
            video_description = video_description.replace(search_keyword, replace_keyword)
            
            print("\n-> Cập nhật dữ liệu thành công!")
            print(f"Số lần từ khóa \"{search_keyword}\" xuất hiện và được thay thế: {occurrences} lần")
            print(f"Mô tả video sau khi thay thế: \"{video_description}\"")
        else:
            print(f"-> Không tìm thấy từ khóa \"{search_keyword}\" phù hợp trong mô tả hiện tại.")

    elif user_choice == "5":
        print("\nThoát chương trình")
        break

    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")