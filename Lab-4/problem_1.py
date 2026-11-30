# Lab 04 - Exercise 1: Campus Resource Tracker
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
    if not resources:
        print("Resource list is empty, so there is nothing to check.\n")
        return
    unavailable = [r for r in resources if r[3] == 0]
    if unavailable:
        display_resources(unavailable)
    else:
        print("All resources are currently in stock.\n")


def find_by_id(resources, resource_id):
    """Return the resource with the given ID, or None if no resource has that ID."""
    for res in resources:
        if res[0] == resource_id:
            return res
    return None


def find_invalid_quantities(resources):
    """Return resources whose quantity is not a valid count (negative or not a whole number)."""
    return [r for r in resources if not isinstance(r[3], int) or r[3] < 0]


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

    print("Test 1: Unknown resource ID (999)")
    found = find_by_id(resources, 999)
    if found is None:
        print("Resource 999 not found. The program reports it instead of crashing.\n")
    else:
        display_resources([found])

    print("Test 2: Negative quantity")
    test_resources = resources + [[106, "Speaker", "Audio", -2]]
    invalid = find_invalid_quantities(test_resources)
    if invalid:
        print("Invalid quantity found (a count cannot be negative):")
        display_resources(invalid)

    print("Test 3: Resource with zero units")
    # Projector (102) has quantity 0, so it must be listed as unavailable.
    find_unavailable(resources)

    print("Test 4: Empty resource list")
    display_resources([])
    search_by_category([], "Electronics")
    find_unavailable([])

    print("Test 5: Non-existent category")
    search_by_category(resources, "Furniture")
