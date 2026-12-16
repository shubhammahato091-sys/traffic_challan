import pandas as pd
from datetime import datetime
from tabulate import tabulate

vehicles = pd.read_csv("vehicles.csv")

vehicle = input("Enter Vehicle Number: ").strip().upper()

result = vehicles[vehicles["Vehicle_No"] == vehicle]

if result.empty:
    print("\n✗ Vehicle Not Found\n")
else:
    owner = result.iloc[0]["Owner"]
    vtype = result.iloc[0]["Vehicle_Type"]
    print(f"\n✓ Vehicle Found: {vehicle}  ({owner}, {vtype})\n")

    speed = int(input("Enter Vehicle Speed (km/h): "))
    speed_limit = int(input("Enter Speed Limit (km/h): "))

    fine = 0
    violations = []

    if speed > speed_limit:
        fine += 1000
        violations.append(f"Overspeeding  (+Rs.1000)  [{speed} km/h in a {speed_limit} km/h zone]")

    signal = input("Signal jump? (Yes/No): ").strip()
    if signal.lower() == "yes":
        fine += 500
        violations.append("Signal Jump  (+Rs.500)")

    date = datetime.now().strftime("%d-%m-%Y")

    # ---------- Decorated receipt ----------
    width = 40
    print("\n" + "=" * width)
    print("        TRAFFIC CHALLAN RECEIPT")
    print("=" * width)
    print(f" Vehicle No. : {vehicle}")
    print(f" Owner       : {owner}")
    print(f" Date        : {date}")
    print("-" * width)
    if violations:
        print(" Violations:")
        for v in violations:
            print(f"   - {v}")
    else:
        print(" No violations. Drive safe!")
    print("-" * width)
    print(f" TOTAL FINE  : Rs. {fine}")
    print("=" * width + "\n")

    new_challan = pd.DataFrame({
        "Vehicle_No": [vehicle],
        "Speed": [speed],
        "Speed_Limit": [speed_limit],
        "Fine": [fine],
        "Signal_Jump": [signal],
        "Date": [date]
    })

    new_challan.to_csv("challan.csv", mode="a", header=False, index=False)
    print("Challan Generated and Saved Successfully!\n")

    # ---------- Decorated history table ----------
    print("----- Challan History -----")
    challan = pd.read_csv("challan.csv")
    print(tabulate(challan, headers="keys", tablefmt="fancy_grid", showindex=False))