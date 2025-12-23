import math

lang = "Ukrainian" 

messages = {
    "Ukrainian": {
        "input": "Введіть сторони трикутника a, b, c: ",
        "exists": "Трикутник з сторонами {}, {}, {} існує.",
        "not_exists": "Трикутник з такими сторонами не існує.",
        "is_rect": "Трикутник є прямокутним",
        "not_rect": "Трикутник не є прямокутним",
        "hyp": "Гіпотенуза: ",
        "cat1": "Катет1: ",
        "cat2": "Катет2: "
    }
}

m = messages["Ukrainian"]

try:
    data = input(m["input"]).split()
    a, b, c = sorted([float(x) for x in data])
    
    if a + b > c:
        print(f"\033[34m{m['exists'].format(int(a), int(b), int(c))}\033[0m")
        
        if math.isclose(a**2 + b**2, c**2):
            print(f"\033[32m{m['is_rect']}\033[0m")
            print(f"{m['hyp']} {int(c)}")
            print(f"{m['cat1']} {int(a)}")
            print(f"{m['cat2']} {int(b)}")
        else:
            print(m["not_rect"])
    else:
        print(f"\033[31m{m['not_exists']}\033[0m")
except ValueError:
    print("Помилка: введіть три числа через пробіл.")