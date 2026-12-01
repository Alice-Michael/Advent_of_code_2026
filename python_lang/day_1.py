from collections import Counter

class day_1:
    """
    The object comes in, reads the file, calculates the top 3.  Then the main
    caller can print them, or get the multiple for the top 3.
    """
    def __init__(self):
        self.FILE = "input_d1.txt"
        self.list = self._load_list()
        self.top_3 = self._set_top_3()

        
    def _load_list(self):
        counts = Counter()
        with open(self.FILE, "r") as file:
            for line in file:
                item = line.strip()
                if item:
                    num = int(item)
                    counts[num] += 1

        return list(counts.items())

    
    def _set_top_3(self):
        top_3 = []
        for i in self.list:
            top_3.append(i)
            top_3.sort(key=lambda pair: pair[1], reverse=True)
            if len(top_3) > 3:
                top_3.pop()

        return top_3
            
        
    def show_top_3(self):
        for id, _ in self.top_3:
            print(f"{id}")

            
    def multiply_top_3(self):
        value = 1
        for id, _ in self.top_3:
            value = value * id
        return value
