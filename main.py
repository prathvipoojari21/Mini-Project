
from database.database import initialize_database
from modules.aqi import main as aqi_prediction_menu
from modules.air_quality import air_quality_menu
from modules.waste_management import waste_management_menu
from modules.water_management import water_management_menu
from modules.rainfall_analysis import rainfall_menu
from modules.carbon_footprint import carbon_footprint_menu
from analysis.environmental_analysis import environmental_analysis_menu


def main():
    initialize_database()

    while True:
        print("\nPUNE ENVIRONMENTAL MANAGEMENT SYSTEM")
        print("1. AQI Prediction")
        print("2. Air Quality Analysis")
        print("3. Waste Management")
        print("4. Water Management")
        print("5. Rainfall Analysis")
        print("6. Carbon Footprint")
        print("7. Environmental Analysis")
        print("8. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            aqi_prediction_menu()
        elif choice == "2":
            air_quality_menu()
        elif choice == "3":
            waste_management_menu()
        elif choice == "4":
            water_management_menu()
        elif choice == "5":
            rainfall_menu()
        elif choice == "6":
            carbon_footprint_menu()
        elif choice == "7":
            environmental_analysis_menu()
        elif choice == "8":
            print("Thank you for using the system.")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
