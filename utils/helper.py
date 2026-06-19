from data.champion_pool import champion_pool


def find_champion(champion_id):

    for champion in champion_pool:

        if champion.champion_id == champion_id:

            return champion

    return None