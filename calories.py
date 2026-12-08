import os
import sys

AUTHOR = "Лавров В.О., З-41, варіант 2"

ACTIVITY = {
    "min": (1.2, "сидячий спосіб життя"),
    "low": (1.375, "1-3 тренування на тиждень"),
    "mid": (1.55, "3-5 тренувань на тиждень"),
    "high": (1.725, "6-7 тренувань на тиждень"),
    "max": (1.9, "фізична робота і щоденні тренування"),
}

GOALS = {
    "lose": (-0.15, 2.0, "схуднення"),
    "keep": (0.0, 1.6, "підтримання ваги"),
    "gain": (0.15, 1.8, "набір маси"),
}

FAT_SHARE = 0.25
KCAL_PROTEIN = 4
KCAL_FAT = 9
KCAL_CARBS = 4


def read_number(name, default, low, high):
    raw = os.environ.get(name, str(default))
    try:
        value = float(raw)
    except ValueError:
        raise ValueError(f"{name} має бути числом, отримано '{raw}'")
    if not low <= value <= high:
        raise ValueError(f"{name} має бути в межах {low}..{high}, отримано {value:g}")
    return value


def read_choice(name, default, options):
    value = os.environ.get(name, default).strip().lower()
    if value not in options:
        raise ValueError(f"{name} має бути одним з: {', '.join(options)}")
    return value


def bmr(weight, height, age, sex):
    base = 10 * weight + 6.25 * height - 5 * age
    return base + 5 if sex == "m" else base - 161


def calculate(weight, height, age, sex, activity, goal):
    factor, _ = ACTIVITY[activity]
    shift, protein_per_kg, _ = GOALS[goal]
    base = bmr(weight, height, age, sex)
    tdee = base * factor
    kcal = tdee * (1 + shift)
    protein = protein_per_kg * weight
    fat = kcal * FAT_SHARE / KCAL_FAT
    carbs = (kcal - protein * KCAL_PROTEIN - fat * KCAL_FAT) / KCAL_CARBS
    return {
        "bmr": round(base),
        "tdee": round(tdee),
        "kcal": round(kcal),
        "protein": round(protein),
        "fat": round(fat),
        "carbs": round(carbs),
    }


def print_report(weight, height, age, sex, activity, goal, r):
    line = "+" + "-" * 22 + "+" + "-" * 10 + "+" + "-" * 10 + "+"
    print("=" * 46)
    print(" Калькулятор калорій і БЖВ (Mifflin-St Jeor)")
    print("=" * 46)
    print(f" Стать: {'чоловіча' if sex == 'm' else 'жіноча'}, вік {age:g} р.")
    print(f" Зріст {height:g} см, вага {weight:g} кг")
    print(f" Активність: {activity} ({ACTIVITY[activity][1]}), коеф. {ACTIVITY[activity][0]}")
    print(f" Ціль: {GOALS[goal][2]}")
    print("-" * 46)
    print(f" Базовий обмін (BMR):        {r['bmr']:>6} ккал")
    print(f" З урахуванням активності:   {r['tdee']:>6} ккал")
    print(f" Денна норма під ціль:       {r['kcal']:>6} ккал")
    print(line)
    print(f"| {'Нутрієнт':<20} | {'Грами':>8} | {'ккал':>8} |")
    print(line)
    print(f"| {'Білки':<20} | {r['protein']:>8} | {r['protein'] * KCAL_PROTEIN:>8} |")
    print(f"| {'Жири':<20} | {r['fat']:>8} | {r['fat'] * KCAL_FAT:>8} |")
    print(f"| {'Вуглеводи':<20} | {r['carbs']:>8} | {r['carbs'] * KCAL_CARBS:>8} |")
    print(line)


def main():
    try:
        weight = read_number("WEIGHT", 75, 30, 250)
        height = read_number("HEIGHT", 180, 120, 230)
        age = read_number("AGE", 20, 14, 100)
        sex = read_choice("SEX", "m", ["m", "f"])
        activity = read_choice("ACTIVITY", "mid", list(ACTIVITY))
        goal = read_choice("GOAL", "keep", list(GOALS))
    except ValueError as err:
        print(f"Помилка: {err}")
        sys.exit(1)
    result = calculate(weight, height, age, sex, activity, goal)
    print_report(weight, height, age, sex, activity, goal, result)


if __name__ == "__main__":
    main()
