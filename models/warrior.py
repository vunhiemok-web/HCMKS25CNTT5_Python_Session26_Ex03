from models.champion import Champion


class Warrior(Champion):

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        shield_bonus
    ):

        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.shield_bonus = shield_bonus


    def calculate_skill_damage(self):

        return (

            self.base_atk * 2

            +

            self.shield_bonus

        )