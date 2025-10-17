import random
n = random.randint(1, 50)
tries = 0
print("Rate eine Zahl zwischen 1 und 50!")
while True:
    g = int(input("Dein Tipp: "))
    tries += 1
    if g == n:
        print("Treffer in", tries, "Versuchen!"); break
    print("zu klein" if g < n else "zu groß")
