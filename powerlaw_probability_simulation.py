import math
import random
import matplotlib.pyplot as plt


def estimate_alpha(data, x_min):
    """
    Оцінює параметр α для степеневого розподілу за методом максимальної правдоподібності.
    """
    filtered = [x for x in data if x >= x_min]
    sum_logs = sum(math.log(x / x_min) for x in filtered)
    n = len(filtered)
    return 1 + n / sum_logs


def simulate_events(p_one, N, simulations=1000):
    """
    Імітує серії експериментів, щоб показати розподіл кількості великих подій.
    """
    success_counts = []
    for _ in range(simulations):
        successes = sum(1 for _ in range(N) if random.random() < p_one)
        success_counts.append(successes)
    return success_counts


def main():
    print("\n==============================")
    print("  ОЦІНКА РІДКІСНИХ ПОДІЙ (POWER-LAW)")
    print("==============================\n")

    print("1) ВВЕДЕННЯ НАБОРУ ДАНИХ")
    print("   Це ваші історичні спостереження.")
    print("   Наприклад: 1000, 2500, 1300, 1400")
    raw_data = input("\nВведіть дані через кому: ")

    data = [float(x.strip()) for x in raw_data.split(",")]
    default_x_min = min(data)

    print("\n2) x_min — мінімальне значення, з якого дані вважаються 'хвостом'.")
    print("   Якщо не знаєте — просто натисніть Enter.")
    print(f"   Приклад: {default_x_min}")
    x_min_input = input(f"\nВведіть x_min (за замовчуванням {default_x_min}): ")

    x_min = float(x_min_input) if x_min_input else default_x_min

    print("\n3) Вибір параметра α — показує крутість хвоста.")
    print("   Можна ввести вручну або обчислити автоматично.")
    alpha_choice = input("\nВвести α самостійно? (y/n): ").strip().lower()

    if alpha_choice == 'y':
        print("\nα має бути > 1 (зазвичай 1.5–4 для реальних даних).")
        alpha = float(input("Введіть α: "))
    else:
        print("\nОбчислюю α автоматично...")
        alpha = estimate_alpha(data, x_min)

    print(f"\nОцінене α = {alpha:.6f}")

    print("\n4) x_target — подія, ймовірність якої ви хочете оцінити.")
    print("   Наприклад: якщо хочете дізнатися шанс події ≥ 10 000 — введіть 10000.")
    x_target = float(input("\nВведіть x_target: "))

    print("\n5) N — кількість незалежних спроб / днів / транзакцій.")
    print("   Наприклад: якщо хочете оцінити шанс за 250 днів — введіть 250.")
    N = int(input("\nВведіть N (кількість експериментів): "))

    # Розрахунки
    p_one = (x_target / x_min) ** (-(alpha - 1))
    p_at_least_one = 1 - (1 - p_one) ** N

    print("\n==============================")
    print("            РЕЗУЛЬТАТИ")
    print("==============================")
    print(f"Ймовірність однієї події ≥ {x_target} : {p_one:.4f}")
    print(f"Ймовірність хоча б однієї події ≥ {x_target} за {N} спроб: {p_at_least_one:.4f}")

    print("\nПроводжу 1000 симуляцій для побудови розподілу...")
    success_counts = simulate_events(p_one, N)

    # Візуалізація
    plt.hist(success_counts,
             bins=range(max(success_counts) + 2),
             alpha=0.7,
             edgecolor='black')

    plt.title(f"Розподіл кількості подій ≥ {x_target} за {N} спроб")
    plt.xlabel("Кількість успішних подій")
    plt.ylabel("Кількість симуляцій")
    plt.show()


if __name__ == "__main__":
    main()
