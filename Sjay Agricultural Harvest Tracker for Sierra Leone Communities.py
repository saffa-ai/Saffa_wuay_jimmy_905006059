# PROG103 Assignment 1 - Community Data Processing System
# Focus: Agricultural Harvest Tracker for Sierra Leone Communities

KG_TO_LBS_CONVERSION = 2.20462

def record_harvest(data_list):

    print("\n--- Record New Harvest Data ---")
    crop_name = input("Enter the name of the crop (e.g., Cassava, Rice): ").strip()


    if not crop_name:
        print(">> Error: Crop name cannot be empty. Returning to menu.\n")
        return

    try:

        harvest_kg = float(input(f"Enter total harvested weight for {crop_name} (in kg): "))


        if harvest_kg <= 0:
            print(">> Error: Harvest weight must be greater than zero.\n")
        else:
            data_list.append({"crop": crop_name, "weight": harvest_kg})
            print(f">> Success: Logged {harvest_kg:.2f} kg of {crop_name}.\n")

    except ValueError:
        print(">> Error: Invalid input. Please enter numbers only for the weight.\n")


def generate_community_report(data_list):

    if len(data_list) == 0:
        print("\n>> No data available. Please record harvests first.\n")
        return


    total_yield = 0.0
    highest_crop = ""
    highest_yield = 0.0

    print("\n" + "=" * 45)
    print("      COMMUNITY HARVEST DATA REPORT      ")
    print("=" * 45)
    print(f"{'Crop Name':<20} | {'Harvest (kg)':<12} | {'Harvest (lbs)'}")
    print("-" * 45)


    for item in data_list:
        weight_kg = item["weight"]
        weight_lbs = weight_kg * KG_TO_LBS_CONVERSION


        total_yield += weight_kg


        if weight_kg > highest_yield:
            highest_yield = weight_kg
            highest_crop = item["crop"]
        print(f"{item['crop']:<20} | {weight_kg:<12.2f} | {weight_lbs:.2f}")


    average_yield = total_yield / len(data_list)

    print("-" * 45)
    print("DATA ANALYSIS SUMMARY:")
    print(f"Total Crops Tracked:    {len(data_list)}")
    print(f"Total Community Yield:  {total_yield:.2f} kg")
    print(f"Average Yield per Crop: {average_yield:.2f} kg")
    print(f"Highest Yielding Crop:  {highest_crop} ({highest_yield:.2f} kg)")
    print("=" * 45 + "\n")


def main():

    community_data = []

    print("==============================================")
    print("  COMMUNITY AGRICULTURAL DATA PROCESSING APP  ")
    print("==============================================")


    while True:
        print("MAIN MENU")
        print("1. Record Crop Harvest")
        print("2. Generate Community Report")
        print("3. Exit System")


        user_choice = input("Select an option (1-3): ").strip()


        if user_choice == '1':
            record_harvest(community_data)

        elif user_choice == '2':
            generate_community_report(community_data)

        elif user_choice == '3':
            print("\nExiting Community Data Processing System. Goodbye!")
            break

        else:
            print("\n>> Invalid selection. Please choose 1, 2, or 3.\n")



if __name__ == "__main__":
    main()