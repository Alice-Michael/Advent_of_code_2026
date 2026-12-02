from enum import Enum

class Color(Enum):
    r = 1
    o = 2
    y = 3
    g = 4
    b = 5
    v = 6

class day_2:
    def __init__(self):
        self.FILE = "input_d2.txt"
        self.pos = "r"

    def _increment_pos(self, next_val):
        travel = 0

        # Ok we need to do something clever...  If our position
        # has to go all the way around we need to do some extra
        # math to make it around the loop.
        if next_val == self.pos:
            travel = 6
        elif Color[next_val].value < Color[self.pos].value:
            travel = Color.v.value - Color[self.pos].value
            travel = travel + Color[next_val].value
        else:
            travel = Color[next_val].value - Color[self.pos].value

        #change the position before leaving
        self.pos = next_val

        return travel
        
    def calculate_distance(self):
        total_distance = 0
        with open(self.FILE, "r") as file:
            while True:
                next = file.read(1)
                if next in ('', '\n'):
                    break
                total_distance += self._increment_pos(next)
                print(next)
        return total_distance
