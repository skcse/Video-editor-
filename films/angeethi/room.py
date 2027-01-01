"""The room, in picture units (1080 wide, the floor at 900), shared by sim.py and film.py."""
W_, H_, CELL, K = 1080, 900, 4, 3                     # the gas grid is CELL / K = 1.33 picture units
IN = (96, 300, 800, 900)                              # inside: left, top, right, floor
WALL = 36; DOOR = (560, 900); WIN = (430, 610); GAP = 26      # door in the right wall, window in the left wall
STOVE = (230, 815); OUT = (968, 815)                  # the coals: in the room, and outside
