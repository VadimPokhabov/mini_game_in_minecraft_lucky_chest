import random
import time
import asyncio
from mcpi import block
from mcpi.minecraft import Minecraft

# init
mc = Minecraft.create()
px,py,pz = mc.player.getTilePos()

chests = []
switch_for_timer = True
# you can change the values
num_chests = 5
time_limit = 30
max_range = 5


