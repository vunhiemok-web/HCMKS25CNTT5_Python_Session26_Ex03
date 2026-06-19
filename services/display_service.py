from data.champion_pool import champion_pool
from models.warrior import Warrior


def display_pool():

    print("\n=== DANH SÁCH TƯỚNG ===")

    for champion in champion_pool:

        if isinstance(champion, Warrior):

            role = "Warrior"

            special = (
                f"Armor: "
                f"{champion.shield_bonus}"
            )

        else:

            role = "Mage"

            special = (
                f"Mana: "
                f"{champion.ability_power}"
            )


        print(

            champion.champion_id,

            champion.name,

            role,

            special,

            champion.get_combat_power()

        )