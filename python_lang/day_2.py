from enum import Enum
from collections import Counter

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
        self.list = self._load_list()

    def _load_list(self):
        counts = Counter()
        with open(self.FILE, "r") as file:
            while True:
                next = file.read(1)
                if next in ('', '\n'):
                    break
                counts[Color[next].name] += 1
        return list(counts.items())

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
        return total_distance


    def calc_travel(self, start, end):
        distance = 0

        if Color[start].value > Color[end].value:
            distance = 6 - Color[start].value + Color[end].value
        else:
            distance = Color[end].value - Color[start].value

        return distance

    def calc_longest_distance(self):
        """
        Sort the list, so we can grab from the first element and
        then move directly to the end of the list to grab from the
        tail and remove from the list every time.
        """
        opt_distance = 0
        tmp_list = sorted(self.list, key=lambda x: Color[x[0]].value)
        self.pos = "r"

        id, count = self.list[0]
        if id == self.pos:
            opt_distance = opt_distance + (6 * count)
            tmp_list.pop(0)

        while tmp_list:
            # We want to traverse to find the previous value from
            # our current pos.  Because the list is sorted, the
            # next optimal position is the last one in the list.
            next_pos, next_count = tmp_list.pop()
            opt_distance += self.calc_travel(self.pos, next_pos)
            # modify the count because we traveled to this location
            next_count -= 1
            self.pos = next_pos
            opt_distance += (next_count *6)

        return opt_distance
