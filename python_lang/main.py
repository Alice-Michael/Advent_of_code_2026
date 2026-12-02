import sys

from day_1 import day_1
from day_2 import day_2

def main(input):
    if input == 1:
        d1 = day_1()
        d1.show_top_3()
        answer = d1.multiply_top_3()
        print(f"multiplied top value is: {answer}\n")

        d1.show_bottom_3()
        p2_answer = d1.multiply_top_3(initial_top=False)
        print(f"multiplied bottom value is: {p2_answer}\n")

    elif input == 2:
        d2 = day_2()
        total_distance = d2.calculate_distance()
        print(f"Total distance traveled: {total_distance}")
        opt_distance = d2.calc_longest_distance()
        print(f"Optimal distance: {opt_distance}")
    else:
        print("Day number not supported right now")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        day = int(sys.argv[1])
        main(day)
    else:
        print("no day provided, please provide a day number")
    
