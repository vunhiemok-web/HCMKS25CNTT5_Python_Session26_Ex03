from abc import ABC, abstractmethod


class Champion(ABC):

    """
    Lớp trừu tượng đại diện cho 1 quân cờ.
    """

    def __init__(
            self,
            champion_id,
            name,
            base_hp,
            base_atk
    ):

        self.champion_id = champion_id
        self.name = name

        self.base_hp = (
            base_hp
            if base_hp > 0
            else 100
        )

        self.base_atk = (
            base_atk
            if base_atk > 0
            else 100
        )


    @abstractmethod
    def calculate_skill_damage(self):

        """
        Tính sát thương kỹ năng.
        """

        pass


    def get_combat_power(self):

        """
        Tính chiến lực.
        """

        return int(
            self.base_hp
            +
            self.calculate_skill_damage()
            * 1.5
        )


    def __add__(self, other):

        if isinstance(other, Champion):

            return (
                self.get_combat_power()
                +
                other.get_combat_power()
            )

        elif isinstance(other, (int,float)):

            return (
                self.get_combat_power()
                +
                other
            )

        return NotImplemented


    def __radd__(self, other):

        return self.__add__(other)


    def __gt__(self, other):

        return (
            self.get_combat_power()
            >
            other.get_combat_power()
        )