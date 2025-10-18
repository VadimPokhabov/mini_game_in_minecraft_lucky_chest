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


def create_chests(px:int, pz:int):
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


def set_chests(chests:list):
    """
    Set all chest
    :param chests: list
    :return: None
    """
    for chest in chests:
        mc.setBlock(chest, block.CHEST)

