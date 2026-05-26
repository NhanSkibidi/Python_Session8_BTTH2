description = ""

while True:
    print("""
            +==============================================================+
            |        HỆ THỐNG QUẢN LÝ NỘI DUNG SẢN PHẨM SHOPEE             |
            +==============================================================+
            | 1. Nhập dữ liệu sản phẩm và xem báo cáo thống kê             |
            | 2. Chuẩn hóa tên shop                                        |
            | 3. Kiểm tra mã giảm giá hợp lệ                               |
            | 4. Tìm kiếm và thay thế từ khóa trong mô tả sản phẩm         |
            | 5. Thoát chương trình                                        |
            +==============================================================+
""")
    choice = int(input("Nhập lựa chọn của bạn (1-5): "))
    match choice:
        case 1:
            shop = input("Tên shop: ")
            product = input("Tên sản phẩm: ")
            description = input("Mô tả sản phẩm: ")
            category = input("Danh mục sản phẩm: ")
            keywords = input("Danh sách từ khóa: ")
            if shop.strip() == "":
                print("Tên shop không được bỏ trống")
                continue
            if description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue
            shop_name = shop.strip()
            product_name = product.strip().title()
            clean_description = description.strip()
            description_length = len(clean_description)
            clean_category = " ".join(category.split()).lower()
            keyword_list = keywords.split(",")
            if len(keyword_list) > 0:
                keyword_list[0] = keyword_list[0].strip()
            if len(keyword_list) > 1:
                keyword_list[1] = keyword_list[1].strip()
            if len(keyword_list) > 2:
                keyword_list[2] = keyword_list[2].strip()
            if len(keyword_list) > 3:
                keyword_list[3] = keyword_list[3].strip()
            keyword_count = len(keyword_list)
            description_lower = clean_description.lower()
            description_upper = clean_description.upper()
            print(f"Tên shop: {shop_name}")
            print(f"Tên sản phẩm: {product_name}")
            print(f"Mô tả sản phẩm: {clean_description}")
            print(f"Độ dài mô tả: {description_length}")
            print(f"Danh mục sản phẩm: {clean_category}")
            print(f"Danh sách từ khóa: {keyword_list}")
            print(f"Số lượng từ khóa: {keyword_count}")
            print(f"Mô tả viết thường: {description_lower}")
            print(f"Mô tả viết hoa: {description_upper}")
        case 2:
            shop = input("Nhập tên shop: ")
            if shop.strip() == "":
                print("Tên shop không được bỏ trống")
                continue
            print("Tên shop ban đầu:")
            print(shop)
            clean_shop = shop.strip().lower()
            clean_shop = "-".join(clean_shop.split())
            if clean_shop.startswith("shop-") == False:
                clean_shop = "shop-" + clean_shop
            print("Tên shop sau chuẩn hóa:")
            print(clean_shop)
        case 3:
            code = input("Nhập mã giảm giá: ")
            if code == "":
                print("Mã giảm giá không được rỗng")
            elif " " in code:
                print("Mã giảm giá không được chứa khoảng trắng")
            elif len(code) < 6 or len(code) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")
            elif code.isupper() == False:
                print("Mã giảm giá phải viết hoa toàn bộ")
            elif code.isalnum() == False:
                print("Mã giảm giá chỉ chứa chữ và số")
            elif code.startswith("SALE") == False:
                print("Mã giảm giá phải bắt đầu bằng SALE")
            else:
                print("Mã giảm giá hợp lệ")
        case 4:
            if description.strip() == "":
                print("Chưa có mô tả sản phẩm")
                continue
            find_word = input("Nhập từ khóa cần tìm: ")
            replace_word = input("Nhập từ khóa thay thế: ")
            if find_word in description:
                count_word = description.count(find_word)
                new_description = description.replace(find_word, replace_word)
                print(f"Số lần xuất hiện của từ khóa: {count_word}")
                print("Mô tả sau khi thay thế:")
                print(new_description)
                description = new_description
            else:
                print("Không tìm thấy từ khóa")
        case 5:
            print("Thoát chương trình!")
            break
        case _:
            print("Không hợp lệ!")
