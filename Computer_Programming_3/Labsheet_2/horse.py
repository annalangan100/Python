class Horse:
    def __init__(self, world_ranking, value_in_euro):
        self.world_ranking = world_ranking
        self.value_in_euro = value_in_euro

    def display(self):
        print(f"Horse rank: {self.world_ranking}, Value: €{self.value_in_euro:.2f}")

def calculate_horse_values():
    horses = {}
    value = 1000
    for rank in range(100, 0, -1):
        horses[rank] = Horse(rank, value)
        value *= 1.1
    return horses

def main():
    horses = calculate_horse_values()

    while True:
        user_input = input("Enter a horse rank (1-100) or -1 to display all or (or 'q' to quick): ")
        if user_input == 'q':
            break

        try:
            rank = int(user_input)
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue

        if rank == -1:
            for r in range(1, 101):
                horses[r].display()
        elif 1 <= rank <= 100:
            horses[rank].display()
        else:
            print(f"A horse with rank {rank} was not found!")

if __name__ == "__main__":
    main()