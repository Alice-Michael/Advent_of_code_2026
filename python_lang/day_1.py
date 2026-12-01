from collections import Counter

class day_1:
    """
    The object comes in, reads the file, calculates the top 3.  Then the main
    caller can print them, or get the multiple for the top 3.
    """
    def __init__(self):
        self.FILE = "input_d1.txt"
        self.list = self._load_list()

        
    def _load_list(self):
        counts = Counter()
        with open(self.FILE, "r") as file:
            for line in file:
                item = line.strip()
                if item:
                    num = int(item)
                    counts[num] += 1

        return list(counts.items())


    def find_3(self, top=True):
        """
        top is true by default, setting this to false will give us the bottom
        3, allowing us to find the most or least occuring 3 items.
        """
        top_3 = []
        for i in self.list:
            top_3.append(i)
            top_3.sort(key=lambda pair: pair[1], reverse=top)
            if len(top_3) > 3:
                top_3.pop()

        return top_3
            
        
    def show_top_3(self):
        top_3 = self.find_3()
        for id, _ in top_3:
            print(f"{id}")


    def show_bottom_3(self):
        bottom_3 = self.find_3(top=False)
        for id, _ in bottom_3:
            print(f"{id}")


    def multiply_top_3(self, initial_top=True):
        value = 1
        set_of_3 = self.find_3(top=initial_top)

        print(set_of_3)
        
        for id, _ in set_of_3:
            value = value * id
        return value
