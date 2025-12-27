class Cat:
    def __init__(self, weight):
        self.is_sleeping = False
        self.is_eating = False
        self.weight = 5

    def printInfo(self):
        print("="*10)
        print(f"Вес: {self.weight}")
        print("="*10)

    def start_eating(self):
        if self.is_eating:
            print("Кошка уже ест")
            return
        self.is_eating = True
        print("Кошка начала кушать")
        self.weight += 1


    def stop_eating(self):
        if not self.is_running:
            print("Кошка уже наелась!")
            return
        self.is_running = False
        print("Кошка перестала есть.")

    def start_sleeping(self):
        if self.is_sleeping:
            print("Кошка уже спит")
            return
        self.is_sleeping = True
        print("Кошка уснула")

    def stop_sleeping(self):
        if not self.is_sleeping:
            print("Кошка уже борствует")
            return
        self.is_sleeping = False
        print("Кошка борствует.")




        