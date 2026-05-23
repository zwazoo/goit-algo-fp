"""Compare greedy and dynamic programming approaches for selecting food items within a budget."""

def greedy_algorithm(items, budget):
    total_calories = 0
    remaining_budget = budget
    selected_items = []

    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]["calories"] / x[1]["cost"],
        reverse=True
    )

    for item, details in sorted_items:
        if details['cost'] <= remaining_budget:
            selected_items.append(item)
            total_calories += details['calories']
            remaining_budget -= details['cost']

    total_cost = budget - remaining_budget
    return selected_items, total_cost, total_calories

def dynamic_programming(items, budget):
    item_names = list(items.keys())
    
    dp_table = [[0 for x in range(budget + 1)] for y in range(len(items) + 1)]

    for i in range(1, len(items) + 1):
        for w in range(budget + 1):
            if items[item_names[i-1]]['cost'] <= w:
                dp_table[i][w] = max(
                    dp_table[i - 1][w],
                    dp_table[i - 1][w - items[item_names[i - 1]]["cost"]] 
                    + items[item_names[i - 1]]["calories"]
                )
            else:
                dp_table[i][w] = dp_table[i-1][w]

    selected_items = []
    w = budget

    for i in range(len(items), 0, -1):
        if dp_table[i][w] != dp_table[i-1][w]:
            selected_items.append(item_names[i-1])
            w -= items[item_names[i-1]]['cost']

    total_cost = sum(items[name]['cost'] for name in selected_items)
    total_calories = sum(items[name]['calories'] for name in selected_items)

    return selected_items, total_cost, total_calories

if __name__ == "__main__":
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350}
    }
    budget = 100

    greedy_result = greedy_algorithm(items, budget)
    print("Greedy Algorithm Result:")
    print(f"Selected items: {greedy_result[0]}, Total cost: {greedy_result[1]}, Total calories: {greedy_result[2]}")

    dp_result = dynamic_programming(items, budget)
    print("\nDynamic Programming Result:")
    print(f"Selected items: {dp_result[0]}, Total cost: {dp_result[1]}, Total calories: {dp_result[2]}")