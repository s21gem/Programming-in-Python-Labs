# Lab 05 - Exercise 1: Campus Resource Tracker
# Topics: Functions, Lists, Iteration, and Edge-Case Handling

def display_resources(resources):
    """Display all resources in a formatted table."""
    if not resources:
        print("Resource list is currently empty.\n")
        return

    print(f"{'ID':<6} {'Name':<15} {'Category':<15} {'Quantity':<10}")
    print("-" * 50)
    for res in resources:
        res_id, name, category, qty = res
        print(f"{res_id:<6} {name:<15} {category:<15} {qty:<10}")
    print()


def search_by_category(resources, category):
    """Display all resources belonging to a given category."""
    print(f"--- Search Results for Category: '{category}' ---")
    matches = [r for r in resources if r[2].lower() == category.lower()]
    if matches:
        display_resources(matches)
    else:
        print(f"No resources found matching category '{category}'.\n")


def find_unavailable(resources):
    """Identify resources whose available quantity is zero."""
    print("--- Unavailable Resources (Quantity == 0) ---")
    unavailable = [r for r in resources if r[3] == 0]
    if unavailable:
        display_resources(unavailable)
    else:
        print("All resources are currently in stock.\n")


# Sample data provided in the manual
resources = [
    [101, "Laptop", "Electronics", 8],
    [102, "Projector", "Electronics", 0],
    [103, "Whiteboard", "Classroom", 5],
    [104, "Microphone", "Audio", 3],
    [105, "Camera", "Electronics", 2]
]

if __name__ == "__main__":
    print("=== All Available Resources ===")
    display_resources(resources)

    print("=== Filter by Category: Electronics ===")
    search_by_category(resources, "Electronics")

    print("=== Filter Unavailable Resources ===")
    find_unavailable(resources)

    # Testing & Debugging Cases
    print("=== Testing Edge Cases ===")
    print("Test 1: Empty resource list")
    display_resources([])

    print("Test 2: Non-existent category")
    search_by_category(resources, "Furniture")
