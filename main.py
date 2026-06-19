from services.display_service import display_pool

from services.add_service import add_champion

from services.compare_service import compare_champion

from services.team_service import team_power


while True:

    print("""
1. Hiển thị bể tướng
2. Thêm tướng
3. So sánh tướng
4. Tính tổng chiến lực đội hình
5. Thoát
""")


    choice = input("Chọn: ")


    match choice:

        case "1":

            display_pool()


        case "2":

            add_champion()


        case "3":

            compare_champion()


        case "4":

            team_power()


        case "5":

            print("Tạm biệt!")

            break


        case _:

            print("Lựa chọn không hợp lệ!")