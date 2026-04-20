# 21
class MusicPlayer:
    def __init__(self, song):
        self.song = song
        self.is_playing = False

    def play(self):
        if self.is_playing:
            print(f"{self.song} allaqachon chalinmoqda!")
        else:
            self.is_playing = True
            print(f"{self.song} chalinayapti")

    def stop(self):
        if self.is_playing:
            self.is_playing = False
            print("To'xtatildi")
        else:
            print("Hech narsa chalinmayapti")

# 22
class Fan:
    def __init__(self, speed=0):
        self.speed = speed

    def increase(self):
        if self.speed < 5:
            self.speed += 1
            print("Tezlik oshdi")
        else:
            print("Tezlik maksimal darajada!")

    def decrease(self):
        if self.speed > 0:
            self.speed -= 1
            print("Tezlik kamaydi")
        else:
            print("Tezlik allaqachon 0")

# 23
class Tv:
    def __init__(self, channel):
        self.channel = channel

    def nex_channel(self):
        print(f"{self.channel}, kanal")

    def prev_channel(self):
        print(f"{self.channel}, kanal")

t1 = Tv("Keyingi")
t1.nex_channel()

t2 = Tv("Oldingi")
t2.prev_channel()

# 24
class ShopItem:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def show(self):
        print(f"{self.name} - {self.price} so'm")

    def discount(self, chegirma_foiz=0):
        if chegirma_foiz > 0:
            print("Chegirma qo'llandi")

            yangi_narx = self.price * (1 - chegirma_foiz / 100)
            print(f"Yangi narx: {yangi_narx} so'm")
        else:
            print("Chegirma yo'q")


s1 = ShopItem("Olma", 5000)

s1.show()
s1.discount(20)
