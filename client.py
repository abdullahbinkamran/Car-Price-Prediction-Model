import requests
import json
BASE_URL = "http://127.0.0.1:5000"   # Base URL of api
def predict_price():
    print(" CAR PRICE PREDICTION\n")
    resp= requests.get(f"{BASE_URL}/manufacturers")
    manufacturers = resp.json()["manufacturers"]#extracting manufacturers from the response
    print("\nAvailable Manufacturers:")
    for i, name in enumerate(manufacturers, 1):
        print(f"  {i:>2}. {name}")
    choice       = int(input("\nEnter manufacturer number: ")) - 1
    manufacturer = manufacturers[choice]
    model_year   = int(input("Enter model year (e.g. 2020): "))
    engine_cc    = int(input("Enter engine size in CC (e.g. 1600): "))
    mileage      = int(input("Enter mileage in KM (e.g. 50000): "))
    print("\nTransmission:")
    print("  1. Automatic")
    print("  2. Manual")
    trans_choice  = input("Choose (1 or 2): ")
    transmission  = "Automatic" if trans_choice == "1" else "Manual"
    body = {
        "manufacturer" : manufacturer,
        "modelDate"    : model_year,
        "Engine_CC"    : engine_cc,
        "Mileage_KM"   : mileage,
        "Transmission" : transmission
    }
    print("\nAPI")
    resp   = requests.post(f"{BASE_URL}/predict", json=body)
    result = resp.json()
    print(f"\nPredicted Price: {result['predicted_price']}")
    print("\nInput Summary:")
    print(f"  Manufacturer : {manufacturer}")
    print(f"  Year         : {model_year}")
    print(f"  Engine       : {engine_cc} cc")
    print(f"  Mileage      : {mileage:,} KM")
    print(f"  Transmission : {transmission}")
def view_accuracy():
    print("MODEL ACCURACY")
    resp   = requests.get(f"{BASE_URL}/accuracy")
    result = resp.json()
    print(f"\n  R² Score (Accuracy) : {result['r2_score_percent']}%")
    print(f"  Mean Absolute Error : PKR {result['mae_pkr']:,.0f}")
    print(f"\n  {result['note']}")
def view_manufacturers():
    print("\nMANUFACTURERS")
    resp = requests.get(f"{BASE_URL}/manufacturers")
    manufacturers = resp.json()["manufacturers"]
    for i, name in enumerate(manufacturers, 1):
        print(f"  {i:>2}. {name}")
def main():
    print("CAR PRICE PREDICTION SYSTEM")
    while True:
        print("\n  MAIN MENU")
        print("  1 to Predict Car Price")
        print("  2 to View Model Accuracy")
        print("  3 to View All Manufacturers")
        print("  4 to Exit")
        choice = input("\n  Enter choice (1-4): ").strip()
        if choice == "1":
            predict_price()
        elif choice == "2":
            view_accuracy()
        elif choice == "3":
            view_manufacturers()
        elif choice == "4":
            print("\nLEAVING!\n")
            break
        else:
            print("\nInvalid choice. Please enter (1-4)")
if __name__ == "__main__":
    main()