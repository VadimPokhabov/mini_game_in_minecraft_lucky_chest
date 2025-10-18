import random
import time
import asyncio
from mcpi import block
from mcpi.minecraft import Minecraft

# init
mc = Minecraft.create()
px, py, pz = mc.player.getTilePos()

chests = []
switch_for_timer = True
# you can change the values
num_chests = 5
time_limit = 30
max_range = 5


def create_chests(px: int, pz: int):
    """
    Creating random points for chests
    :return random lucky chest
    """
    while len(chests) < num_chests:
        x = px + random.randint(-max_range, max_range)
        z = pz + random.randint(-max_range, max_range)
        y = mc.getHeight(x, z)
        if (x, y, z) not in chests:
            chests.append((x, y, z))
    lucky_chest = random.choice(chests)
    return lucky_chest


def set_chests(chests: list):
    """
    Set all chest
    :param chests: list
    :return: None
    """
    for chest in chests:
        mc.setBlock(chest, block.CHEST)


def clear_chests(chests: list):
    """
    Clear all chests
    :param chests: list
    :return: None
    """
    for chest in chests:
        mc.setBlock(chest, block.AIR)


async def check_for_chest(lucky_chest: tuple):
    """
    Checking for a lucky chest

    PS. You need a sword in your hands,
    be sure to check on the right mouse button
    :param lucky_chest: tuple
    :return: True or False
    """
    global switch_for_timer
    start_time = time.time()
    while time.time() - start_time < time_limit:
        await asyncio.sleep(0.1)
        now_time = time.time() - start_time  # for tests
        print(now_time)  # for tests
        hits = mc.events.pollBlockHits()
        for event in hits:
            h_x, h_y, h_z = event.pos
            if (h_x, h_y, h_z) == lucky_chest:
                mc.postToChat("Have you found a lucky chest")
                switch_for_timer = False
                return True
    mc.postToChat("Time's up! Try again.")
    return False


async def timer(limit: int):
    """
    Time timer.
    Displays information about the elapsed time in the minecraft chat.
    :param limit: int
    :return: None
    """
    global switch_for_timer
    for time_message in range(1, limit + 1):
        mc.postToChat(time_message)
        await asyncio.sleep(1)
        if not switch_for_timer:
            break


async def main():
    """
    Main for start
    :return:None
    """
    global time_limit, chests
    mc.postToChat(f"Find a lucky chest in {time_limit} seconds")
    lucky_chest = create_chests(px,pz)
    set_chests(chests)
    game_win = asyncio.create_task(check_for_chest(lucky_chest))
    timer_ = asyncio.create_task(timer(time_limit))


    await game_win
    await timer_


if __name__ == "__main__":
    asyncio.run(main())
    clear_chests(chests)
