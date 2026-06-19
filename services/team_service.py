from utils.helper import find_champion



def team_power():

    print(

        "\n--- TÍNH CHIẾN LỰC ĐỘI HÌNH ---"

    )


    champion_ids = input(

        "Nhập danh sách mã tướng: "

    ).upper().split(",")



    total_power = 0



    print("\nDanh sách đội hình:")



    index = 1



    for champion_id in champion_ids:



        champion_id = champion_id.strip()



        champion = find_champion(

            champion_id

        )



        if champion is None:



            print(

                f"Mã tướng "

                f"{champion_id}"

                f" không hợp lệ, bỏ qua!"

            )



            continue



        print(

            f"{index}. "

            f"{champion.champion_id}"

            f" - "

            f"{champion.name}"

            f" | Chiến lực: "

            f"{champion.get_combat_power()}"

        )



        total_power += champion



        index += 1



    print(

        "\nTổng chiến lực đội hình:",

        total_power

    )