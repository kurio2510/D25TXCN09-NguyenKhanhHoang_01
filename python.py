import json

players = []


def load_data():
    global players

    try:
        with open("data.json", "r", encoding="utf-8") as file:
            players = json.load(file)
    except:
        players = []


def save_data():
    with open("data.json", "w", encoding="utf-8") as file:
        json.dump(players, file, ensure_ascii=False, indent=4)


def tinh_diem(ban_thang, kien_tao):
    return ban_thang * 2 + kien_tao


def xep_hang(diem):
    if diem > 40:
        return "Vang"
    elif diem > 20:
        return "Bac"
    else:
        return "Dong"


def hien_thi():
    if len(players) == 0:
        print("Danh sach rong!")
        return

    print("-" * 100)
    print(
        f"{'Ma':<10}{'Ten':<20}{'So Tran':<10}{'Ban Thang':<12}{'Kien Tao':<12}{'Diem':<10}{'Danh Hieu'}")
    print("-" * 100)

    for ct in players:
        print(
            f"{ct['ma_ct']:<10}"
            f"{ct['ten']:<20}"
            f"{ct['so_tran']:<10}"
            f"{ct['ban_thang']:<12}"
            f"{ct['kien_tao']:<12}"
            f"{ct['diem_thanh_tich']:<10}"
            f"{ct['danh_hieu']}"
        )


def them():
    ma = input("Nhap ma cau thu: ")

    for ct in players:
        if ct["ma_ct"] == ma:
            print("Ma da ton tai!")
            return

    ten = input("Nhap ten: ")
    so_tran = int(input("Nhap so tran: "))
    ban_thang = int(input("Nhap ban thang: "))
    kien_tao = int(input("Nhap kien tao: "))

    if so_tran < 0 or ban_thang < 0 or kien_tao < 0:
        print("Du lieu phai >= 0!")
        return

    diem = tinh_diem(ban_thang, kien_tao)

    players.append({
        "ma_ct": ma,
        "ten": ten,
        "so_tran": so_tran,
        "ban_thang": ban_thang,
        "kien_tao": kien_tao,
        "diem_thanh_tich": diem,
        "danh_hieu": xep_hang(diem)
    })

    save_data()
    print("Them thanh cong!")


def cap_nhat():
    ma = input("Nhap ma cau thu: ")

    for ct in players:

        if ct["ma_ct"] == ma:

            ct["ban_thang"] = int(input("Nhap ban thang moi: "))
            ct["kien_tao"] = int(input("Nhap kien tao moi: "))

            diem = tinh_diem(
                ct["ban_thang"],
                ct["kien_tao"]
            )

            ct["diem_thanh_tich"] = diem
            ct["danh_hieu"] = xep_hang(diem)

            save_data()

            print("Cap nhat thanh cong!")
            return

    print("Khong tim thay!")


def xoa():
    ma = input("Nhap ma cau thu can xoa: ")

    for ct in players:

        if ct["ma_ct"] == ma:

            while True:

                confirm = input(
                    "Ban co chac muon xoa? (y/n): ").lower()

                if confirm == "y":
                    players.remove(ct)
                    save_data()
                    print("Da xoa!")
                    return

                elif confirm == "n":
                    print("Da huy!")
                    return

                else:
                    print("Vui long nhap y hoac n!")

    print("Khong tim thay!")


def tim_kiem():
    keyword = input("Nhap ten hoac ma: ").lower()

    found = False

    for ct in players:

        if keyword in ct["ten"].lower() or keyword == ct["ma_ct"].lower():
            print(ct)
            found = True

    if not found:
        print("Khong tim thay!")


def sap_xep():
    print("1. Diem thanh tich giam dan")
    print("2. Ban thang giam dan")

    choice = input("Chon: ")

    if choice == "1":

        players.sort(
            key=lambda ct: ct["diem_thanh_tich"],
            reverse=True
        )

    elif choice == "2":

        players.sort(
            key=lambda ct: ct["ban_thang"],
            reverse=True
        )

    else:
        print("Lua chon khong hop le!")
        return

    print("Sap xep thanh cong!")
    hien_thi()


def thong_ke_danh_hieu():
    vang = 0
    bac = 0
    dong = 0

    for ct in players:

        if ct["danh_hieu"] == "Vang":
            vang += 1

        elif ct["danh_hieu"] == "Bac":
            bac += 1

        else:
            dong += 1

    print(f"Vang: {vang}")
    print(f"Bac: {bac}")
    print(f"Dong: {dong}")


def thong_ke_so_luong():
    thong_ke_danh_hieu()


def max_min():
    if len(players) == 0:
        print("Danh sach rong!")
        return

    max_ct = max(
        players,
        key=lambda ct: ct["diem_thanh_tich"]
    )

    min_ct = min(
        players,
        key=lambda ct: ct["diem_thanh_tich"]
    )

    print("\nCau thu thanh tich cao nhat:")
    print(max_ct)

    print("\nCau thu thanh tich thap nhat:")
    print(min_ct)


load_data()

while True:

    print("\n========== QUAN LY CAU THU ==========")
    print("1. Hien thi danh sach cau thu")
    print("2. Them moi cau thu")
    print("3. Cap nhat cau thu")
    print("4. Xoa cau thu")
    print("5. Tim kiem cau thu")
    print("6. Sap xep danh sach cau thu")
    print("7. Thong ke danh hieu")
    print("8. Thong ke so luong theo danh hieu")
    print("9. Hien thi cau thu nhieu/it thanh tich nhat")
    print("10. Thoat")

    choice = input("Nhap lua chon: ")

    if choice == "1":
        hien_thi()

    elif choice == "2":
        them()

    elif choice == "3":
        cap_nhat()

    elif choice == "4":
        xoa()

    elif choice == "5":
        tim_kiem()

    elif choice == "6":
        sap_xep()

    elif choice == "7":
        thong_ke_danh_hieu()

    elif choice == "8":
        thong_ke_so_luong()

    elif choice == "9":
        max_min()

    elif choice == "10":
        print("Tam biet!")
        break

    else:
        print("Lua chon khong hop le!")
