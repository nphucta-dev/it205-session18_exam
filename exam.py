inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def check_choice(choice) -> int:
    try:
        test = int(choice)
        if test <= 0 or test > 4:
            print("Lựa chọn không hợp lệ")
    except ValueError:
        print("Vui lòng nhập vào số!!!")
        return
    return test

def print_product(inventory):
    if len(inventory) == 0:
        print("Không có hàng trong kho!!")
    print(" Danh sách hàng tồn kho ".center(30,"-"),)
    id_header = 'Mã SP'
    name_header = 'Tên sản phẩm'
    qty_header = 'Số lượng'

    max_length_id = len(id_header)
    max_length_name = len(name_header)
    max_length_qty = len(qty_header)

    for item in inventory:
        if max_length_id < len(item["id"]):
            max_length_id = len(item["id"])

        if max_length_name  < len(item["name"]):
            max_length_name = len(item["name"])

    header = f"{id_header:<{max_length_id}} | {name_header:<{max_length_name}} | {qty_header:<{max_length_qty}}"
    print(header)
    print("-" * len(header))

    for item in inventory:
        print(f"{item['id']:<{max_length_id}} | {item['name']:<{max_length_name}} | {item['quantity']:<{max_length_qty}}")

def create_order(inventory):
    print("— Thêm sản phẩm —")

    while True:
        order_id = input("Nhập mã sản phẩm: ").strip().upper()
        if not order_id:
            print("Mã sản phẩm không được để trống!")
            continue
        break

    for order in inventory:
        if order['id'] == order_id:
            print("Mã sản phẩm đã tổn tại")
            return

    while True:
        product_name = input("Nhập tên sản phẩm: ").strip()
        if not product_name:
            print("Tên sản phẩm không được để trống!")
            continue
        if product_name.isdigit():
            print("Tên sản phẩm không hợp lệ!")
            continue
        break

    while True:
        raw_price = input("Nhập vào số lượng sản phẩm: ").strip()
        if int(raw_price) <= 0:
            print("số sản phẩm không được bé hơn 0")
            continue
        total_amount = int(raw_price)
        break

    new_order = {
        'id': order_id,
        'name': product_name,
        'quantity': total_amount,
    }
    inventory.append(new_order)
    print(f"sản phẩm {order_id} đã được tạo thành công!")

while True:
    print("=" * 50)
    print(f"{'QUẢN LÝ KHO HÀNG - GROCERY STORE':^50}")
    print("=" * 50)
    print("1. Xem danh sách hàng tôn kho")
    print("2. Nhập thêm hàng hóa mới")
    print("3. Cập nhật sô lượng tôn kho theo ID")
    print("4. Thoát chương trình")
    print("=" * 50)
    choice = input("Nhập vào lựa chọn của bạn (1-4): ")
    choice = check_choice(choice)
    if choice == None:
        continue
    match choice:
        case 1:
            print_product(inventory)
        case 2:
            create_order(inventory)
        case 3: 
            pass
        case 4:
            break
