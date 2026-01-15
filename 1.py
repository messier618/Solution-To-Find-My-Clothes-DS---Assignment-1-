def arrange_almirah(clothes):
    shelves = {
        "Casual": [],
        "Formal": [],
        "Traditional": []
    }

    for item, category in clothes:
        if category in shelves:
            shelves[category].append(item)

    return shelves


n = int(input("Enter number of clothes: "))
clothes = []

for i in range(n):
    item = input("Enter cloth name: ")
    category = input("Enter category (Casual/Formal/Traditional): ")
    clothes.append((item, category))

print(arrange_almirah(clothes))