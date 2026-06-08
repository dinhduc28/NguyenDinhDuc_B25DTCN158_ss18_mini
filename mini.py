products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]
# chức năng 1

def show_products(products_list):
    if len(products_list) == 0:
        print("Cửa hàng hiện chưa có sản phẩm nào!")
    else:
        print("\n--- DANH SÁCH SẢN PHẨM ---")
        print("{:<10}| {:<20}| {:<10}".format("ID", "Tên sản phẩm", "Giá bán"))
        print("-" * 45)

        for i in range(len(products_list)):
            print("{:<10}| {:<20}| {:<10}".format(
                products_list[i]['id'],
                products_list[i]['name'],
                products_list[i]['price']
            ))

        print("-" * 45)

# chức năng 2

def add_product(products_list):
    print("\n--- THÊM SẢN PHẨM MỚI ---")

    product_id = input("Nhập mã sản phẩm (ID): ")

    while product_id == "":
        product_id = input("Mã sản phẩm không được để trống! Nhập lại: ")

    product_name = input("Nhập tên sản phẩm: ")

    while product_name == "":
        product_name = input("Tên sản phẩm không được để trống! Nhập lại: ")
    
    price = int(input("Nhập giá bán: "))


    while price <= 0:
        price = int(input("Giá bán phải lớn hơn 0! Nhập lại: "))

    new_product = {
        'id': product_id,
        'name': product_name,
        'price': price
    }

    products_list.append(new_product)

    print("\nThêm sản phẩm thành công!")

# chức năng 3

def update_price(products_list):
    print("\n--- CẬP NHẬT GIÁ SẢN PHẨM ---")

    product_id = input("Nhập mã sản phẩm cần sửa giá: ")

    found = False

    for i in range(len(products_list)):
        if products_list[i]['id'] == product_id:
            found = True

            print("Tìm thấy sản phẩm:",
                  products_list[i]['name'],
                  "(Giá hiện tại:", products_list[i]['price'], ")")

            new_price = int(input("Nhập giá mới: "))

            while new_price <= 0:
                new_price = int(input("Giá bán phải lớn hơn 0! Nhập lại: "))

            products_list[i]['price'] = new_price

            print("\nCập nhật giá thành công!")
            break

    if found == False:
        print("\nKhông tìm thấy sản phẩm có mã [{}]!".format(product_id))

while True:
    print("===========================================")
    print("     QUẢN LÝ CỬA HÀNG -MINI STORE          ")
    print("===========================================")
    print("1.Xem danh sách sản phẩm hiện có")
    print("2.Thêm mới một sản phẩm")
    print("3.Cập nhật giá sản phẩm theo ID")
    print("4.Thoát chương trình !")

    choice=input("Mời bạn nhập lựa chọn (1-4): ")

    if choice =="1":
        show_products(products)
    elif choice=="2":
        add_product(products)
    elif choice=="3":
        print()
    elif choice=="4":
        print("Cảm ơn bạn đã sử dụng phần mềm!")
        break
    else:
        print("lựa chọn không hợp lệ ")