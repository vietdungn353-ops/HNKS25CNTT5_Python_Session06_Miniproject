laptop = 0
phone = 0
tablet = 0
while True:
    choice = int(input("""
    _____________________________________
    |                MENU               |
    |-----------------------------------|
    | 1. Xem báo cáo tồn kho            |
    | 2. Nhập kho                       |
    | 3. Xuất kho                       |
    | 4. Cảnh báo hàng tồn kho thấp     |
    | 5. Thoát chương trình             |
    |-----------------------------------|
    Mời bạn nhập lựa chọn: 
    """))
    if choice == 1:
        print("Hàng tồn kho:")
        print(f"Laptop: {laptop}")
        print("Laptop: ", end = "" )
        for i in range(laptop):
            print("*", end="")

        print(f"Phone: {phone}")
        print("Phone: ", end = "" )
        for i in range(phone):
            print("*", end="")

        print(f"Table: {tablet}")
        print("Tablet: ", end = "" )
        for i in range(tablet):
            print("*", end="")
        
    elif choice == 2:
        import_goods = int(input("""
        ________________________
        |    HÀNG TRONG KHO    |
        |----------------------|
        | 1. Laptop            |
        | 2. Phone             |
        | 3. Table             |
        |----------------------|
        Hãy nhập hàng bạn muốn nhập:  
        """))
        count = int(input("Hãy nhập số lượng bạn muốn nhập: "))
        if count < 0:
            print("Dữ liệu lỗi") 
        else:
            if import_goods == 1:
                laptop += count
            if import_goods == 2:
                phone += count
            if import_goods == 3:
                tablet += count
            print("Thêm hàng thành công")

    elif choice == 3:
        shipping_goods = int(input("""
        ________________________
        |    HÀNG TRONG KHO    |
        |----------------------|
        | 1. Laptop            |
        | 2. Phone             |
        | 3. Table             |
        |----------------------|
        Hãy nhập hàng bạn muốn xuất: 
        """))
        count = int(input("Hãy nhập số lượng bạn muốn xuất: "))
        if shipping_goods == 1:
            if count > laptop:
                print("Số lượng hàng trong kho không đủ")
            else:
                laptop -= count
                print("Xuất hàng thành công")
        
        if shipping_goods == 2:
            if count > phone:
                print("Số lượng trong kho không đủ")
            else:
                phone -= count
                print("Xuất kho thành công")

        if shipping_goods == 3:
            if count > tablet:
                print("Số lượng trong kho không đủ")
            else:
                tablet -= count
                print("Xuất kho thành công")
            
    elif choice == 4:

        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết(Chỉ còn {laptop} sản phẩm)")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết(Chỉ còn {phone} sản phẩm)")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết(Chỉ còn {tablet} sản phẩm)")

    elif choice == 5:
        print("Kết thúc chương trình")
        exit()
    else:
        print("Dữ liệu không hợp lệ!!!")