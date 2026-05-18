class Game:
    def __init__(self, name, size, players):
        self.name = name
        self.size = size
        self.players = players
        self.score = 0

    def info(self):
        print(self.name)
        print(self.size)

    def start(self):
        print("Oyin boshlandi")

    def stop(self):
        print("Oyin tugadi")

    def add_player(self, n):
        self.players += n
        print(self.players)

    def add_score(self, s):
        self.score += s
        print(self.score)

    def reset(self):
        self.score = 0
        print("Score reset")

    def pause(self):
        print("Pauza")

    def resume(self):
        print("Davom etmoqda")

    def win(self):
        print("G'alaba")


g1 = Game("PUBG", 4, 100)

g1.info()
g1.start()
g1.add_player(20)
g1.add_score(5)
g1.pause()
g1.resume()
g1.win()
g1.stop()