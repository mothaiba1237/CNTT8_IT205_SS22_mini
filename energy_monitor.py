import logging


def show_devices(devices):
    """Hiển thị danh sách thiết bị."""

    if len(devices) == 0:
        print("Hệ thống hiện chưa có thiết bị giám sát nào!")
        return

    print("\n── DANH SÁCH THIẾT BỊ GIÁM SÁT ──")
    print(
        "MÃ TB | VỊ TRÍ PHÂN XƯỞNG      | "
        "CHỈ SỐ CŨ | CHỈ SỐ MỚI | TRẠNG THÁI"
    )

    print("-" * 70)

    for device in devices:
        print(
            f"{device['id']:<5} | "
            f"{device['location']:<22} | "
            f"{device['old_index']:<10} | "
            f"{device['new_index']:<10} | "
            f"{device['status']}"
        )

    print("-" * 70)


def update_indices(devices):
    """Cập nhật chỉ số điện."""

    print("\n── CẬP NHẬT CHỈ SỐ ĐIỆN ──")

    device_id = input("Nhập mã thiết bị: ").upper()

    found_device = None

    for device in devices:
        if device["id"] == device_id:
            found_device = device
            break

    if found_device is None:
        print(
            "[Lỗi] (ERR-E01): "
            "Mã thiết bị này không tồn tại "
            "trong danh sách hệ thống"
        )
        return

    while True:
        try:
            old_index = int(input("Nhập chỉ số cũ: "))

            if old_index < 0:
                print("Chỉ số phải >= 0")
                continue

            break

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

    while True:
        try:
            new_index = int(input("Nhập chỉ số mới: "))

            if new_index < 0:
                print("Chỉ số phải >= 0")
                continue

            if new_index < old_index:
                print(
                    "[Lỗi] (ERR-E02): "
                    "Chỉ số mới không được nhỏ hơn "
                    "chỉ số cũ!"
                )
                continue

            break

        except ValueError:
            print("Vui lòng nhập số hợp lệ!")

    found_device["old_index"] = old_index
    found_device["new_index"] = new_index

    print(
        f"[Thành công]: Thiết bị {device_id} "
        "đã được cập nhật số liệu mới"
    )


def activate_overload(devices):
    """Kích hoạt trạng thái quá tải."""

    print("\n── KÍCH HOẠT TRẠNG THÁI CẢNH BÁO ──")

    device_id = input(
        "Nhập mã thiết bị cần duyệt: "
    ).upper()

    found_device = None

    for device in devices:
        if device["id"] == device_id:
            found_device = device
            break

    if found_device is None:
        print(
            "[Lỗi] (ERR-E01): "
            "Mã thiết bị này không tồn tại "
            "trong danh sách hệ thống"
        )
        return

    if found_device["status"] == "Overload":
        print(
            "[Lỗi] (ERR-E04): "
            "Thao tác bị hủy! Thiết bị này "
            "đã được kích hoạt trạng thái "
            "OVERLOAD từ trước!"
        )
        return

    consumption = (
        found_device["new_index"]
        - found_device["old_index"]
    )

    print(
        f"Tìm thấy thiết bị tại: "
        f"{found_device['location']} "
        f"(Lượng tiêu thụ: "
        f"{consumption} kWh)"
    )

    if consumption > 5000:
        found_device["status"] = "Overload"

        logging.warning(
            f"[Cảnh báo]: Thiết bị "
            f"{device_id} đã vượt ngưỡng "
            f"tiêu thụ an toàn, chuyển "
            f"sang OVERLOAD!"
        )

        print(
            f"[Thành công]: Thiết bị "
            f"{device_id} đã được kích hoạt "
            f"trạng thái OVERLOAD!"
        )
    else:
        print(
            "Thiết bị chưa vượt ngưỡng "
            "cảnh báo."
        )


def calculate_energy_financials(devices):
    """
    Trả về:
    (
        total_consumption,
        discount_percent,
        final_cost
    )
    """

    total_consumption = 0

    for device in devices:
        total_consumption += (
            device["new_index"]
            - device["old_index"]
        )

    base_cost = total_consumption * 3000

    discount_percent = 0

    if total_consumption >= 50000:
        discount_percent = 3

    final_cost = (
        base_cost
        - (base_cost * discount_percent / 100)
    )

    return (
        total_consumption,
        discount_percent,
        int(final_cost)
    )


def display_financial_report(devices):
    """Hiển thị báo cáo tài chính."""

    total, discount, cost = (
        calculate_energy_financials(devices)
    )

    print(
        "\n── BÁO CÁO TÀI CHÍNH NĂNG LƯỢNG ──"
    )

    print(
        f"+ Tổng lượng điện tiêu thụ "
        f"thực tế: {total:,} kWh"
    )

    print(
        f"+ Tỷ lệ chiết khấu áp dụng "
        f"từ nhà nước: {discount}%"
    )

    print(
        f"+ Tổng chi phí năng lượng "
        f"phải trả sau chiết khấu: "
        f"{cost:,} VND"
    )


def display_menu():
    """Hiển thị menu."""

    print("\n===================================")
    print(" SMART ENERGY MONITOR - PHÒNG CƠ ĐIỆN ")
    print("===================================")
    print("1. Xem danh sách thiết bị giám sát")
    print("2. Cập nhật chỉ số điện tiêu thụ")
    print("3. Kích hoạt trạng thái cảnh báo")
    print("4. Tính tổng lượng điện & chi phí")
    print("5. Thoát chương trình")


def main():
    """Hàm điều phối chính."""

    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s - "
            "%(levelname)s - "
            "%(message)s"
        )
    )

    devices = [
        {
            "id": "M01",
            "location": "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location": "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:
        display_menu()

        try:
            choice = int(
                input(
                    "\nMời chọn chức năng "
                    "(1-5): "
                )
            )

            if choice == 1:
                show_devices(devices)

            elif choice == 2:
                update_indices(devices)

            elif choice == 3:
                activate_overload(devices)

            elif choice == 4:
                display_financial_report(
                    devices
                )

            elif choice == 5:
                print(
                    "\nCảm ơn bạn đã sử dụng "
                    "phần mềm Smart Energy "
                    "Monitor!"
                )

                print(
                    "[Chương trình kết thúc]"
                )

                break

            else:
                print(
                    "Vui lòng chọn từ 1 đến 5."
                )

        except ValueError:
            print(
                "Vui lòng nhập số từ 1 đến 5!"
            )


if __name__ == "__main__":
    main()