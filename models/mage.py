from models.champion import Champion


class Mage(Champion):

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        ability_power
    ):

        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.ability_power = ability_power


    def calculate_skill_damage(self):

        return (

            self.base_atk

            *

            self.ability_power

        )