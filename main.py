import csv


def load_inventory(filename):
    records = []
    with open(filename, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["id"] = int(row["id"])
            records.append(row)
    return records


def linear_search(records, target_id):
    comparisons = 0
    for record in records:
        comparisons += 1
        if record["id"] == target_id:
            return record, comparisons
    return None, comparisons


def binary_search(sorted_records, target_id):
    comparisons = 0
    left, right = 0, len(sorted_records) - 1
    while left <= right:
        mid = (left + right) // 2
        comparisons += 1
        if sorted_records[mid]["id"] == target_id:
            return sorted_records[mid], comparisons
        elif sorted_records[mid]["id"] < target_id:
            left = mid + 1
        else:
            right = mid - 1
    return None, comparisons


def main():
    filename = "Robotics_Inventory.csv"
    inventory = load_inventory(filename)
    sorted_records = sorted(inventory, key=lambda x: x["id"])

    print("=-=-= Robotics Inventory Search =-=-=")

    while True:
        search = input("\nEnter an equipment ID to search for (or q to quit): ").strip()

        if search.lower() == "q":
            print("Exiting the program.")
            break

        if not search.isdigit():
            print("Invalid input. Please enter a valid equipment ID.")
            continue

        target_id = int(search)

        print("Choose a search method:")
        print("1. Linear Search")
        print("2. Binary Search")
        choice = input("Enter your choice (1 or 2): ").strip()

        if choice == "1":
            result, comparisons = linear_search(inventory, target_id)
        elif choice == "2":
            result, comparisons = binary_search(sorted_records, target_id)
        else:
            print("Invalid choice. Please select 1 or 2.")
            continue

        if result is not None:
            print("\n=-=-= Equipment found =-=-=")
            print(f"ID:             {result['id']}")
            print(f"Item Name:      {result['item_name']}")
            print(f"Category:       {result['category']}")
            print(f"Location:       {result['location']}")
            print(f"Comparisons:    {comparisons}")
        else:
            print(f"\n No equipment found with the given ID ({target_id}).")


if __name__ == "__main__":
    main()
