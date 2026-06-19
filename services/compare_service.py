from utils.helper import find_champion


def compare_champion():

    print(
        "\n--- SO SÁNH 2 TƯỚNG ---"
    )


    id1 = input(
        "Nhập mã tướng thứ nhất: "
    ).strip().upper()


    id2 = input(
        "Nhập mã tướng thứ hai: "
    ).strip().upper()



    champion1 = find_champion(id1)

    champion2 = find_champion(id2)



    if champion1 is None:

        print(

            f"Mã tướng "

            f"{id1}"

            f" không hợp lệ!"

        )

        return



    if champion2 is None:

        print(

            f"Mã tướng "

            f"{id2}"

            f" không hợp lệ!"

        )

        return



    print("\nThông tin so sánh:")


    print(

        champion1.champion_id,

        "-",

        champion1.name,

        "| Chiến lực:",

        champion1.get_combat_power()

    )


    print(

        champion2.champion_id,

        "-",

        champion2.name,

        "| Chiến lực:",

        champion2.get_combat_power()

    )



    if champion1 > champion2:

        print(

            f"\nKết quả: "

            f"{champion1.champion_id}"

            f" - "

            f"{champion1.name}"

            f" mạnh hơn "

            f"{champion2.champion_id}"

            f" - "

            f"{champion2.name}"

        )


    else:

        print(

            f"\nKết quả: "

            f"{champion2.champion_id}"

            f" - "

            f"{champion2.name}"

            f" mạnh hơn "

            f"{champion1.champion_id}"

            f" - "

            f"{champion1.name}"

        )