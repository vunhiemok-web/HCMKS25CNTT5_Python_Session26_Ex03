from data.champion_pool import champion_pool

from models.warrior import Warrior

from models.mage import Mage

from utils.helper import find_champion


def add_champion():

    print("""
1. Warrior
2. Mage
""")

    choice = input("Chọn hệ: ")


    champion_id = input(
        "Nhập mã tướng: "
    ).strip().upper()


    if find_champion(champion_id):

        print("Mã tướng đã tồn tại!")

        return


    name = input(
        "Nhập tên tướng: "
    ).strip()


    try:

        hp = int(input("Nhập HP: "))

        atk = int(input("Nhập ATK: "))


        if choice == "1":

            armor = int(
                input(
                    "Nhập Armor: "
                )
            )

            champion = Warrior(

                champion_id,

                name,

                hp,

                atk,

                armor

            )


        elif choice == "2":

            ability_power = float(

                input(
                    "Nhập Ability Power: "
                )

            )


            champion = Mage(

                champion_id,

                name,

                hp,

                atk,

                ability_power

            )


        else:

            print(
                "Lựa chọn không hợp lệ!"
            )

            return


        champion_pool.append(
            champion
        )


        print(
            f"\nThêm {champion.name} thành công!"
        )


        print(

            f"Mã: "

            f"{champion.champion_id}"

            f" | "

            f"Tên: "

            f"{champion.name}"

            f" | "

            f"Chiến lực: "

            f"{champion.get_combat_power()}"

        )


    except ValueError:

        print(

            "Dữ liệu nhập không hợp lệ!"

        )