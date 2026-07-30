class Household:
    def __init__(self, house_number, units_consumed, solar_generation):
        self.house_number = house_number
        self.units_consumed = units_consumed
        self.solar_generation = solar_generation
        self.net_usage = 0
        self.bill = 0.0
        self.is_green_eligible = False

    def calculate_net_usage(self):
        self.net_usage = self.units_consumed - self.solar_generation

    def calculate_bill(self):
        billable_units = max(0, self.net_usage)
        bill = 0.0

        if billable_units <= 100:
            bill = billable_units * 3.50
        elif billable_units <= 300:
            bill = (100 * 3.50) + ((billable_units - 100) * 5.00)
        else:
            bill = (100 * 3.50) + (200 * 5.00) + ((billable_units - 300) * 7.00)

        self.bill = bill

    def check_green_incentive(self):
        if self.solar_generation >= (0.5 * self.units_consumed) and self.solar_generation > 0:
            self.is_green_eligible = True
        else:
            self.is_green_eligible = False


class SmartCitySystem:
    def __init__(self):
        self.households = []

    def add_household(self, house_number, units_consumed, solar_generation):
        house = Household(house_number, units_consumed, solar_generation)
        house.calculate_net_usage()
        house.calculate_bill()
        house.check_green_incentive()
        self.households.append(house)

    def generate_report(self):
        if not self.households:
            print("No household data available.")
            return

        print("\n" + "="*65)
        print(f"{'SMART CITY ELECTRICITY & GREEN ENERGY REPORT':^65}")
        print("="*65)
        print(f"{'House No':<12} | {'Consumed':<10} | {'Solar':<8} | {'Net Usage':<10} | {'Bill ($)':<8} | {'Green Incentive'}")
        print("-" * 65)

        total_consumption = 0
        total_solar = 0
        total_revenue = 0.0
        highest_consumer = self.households[0]
        green_eligible_list = []

        for h in self.households:
            print(f"{h.house_number:<12} | {h.units_consumed:<10} | {h.solar_generation:<8} | {h.net_usage:<10} | ${h.bill:<7.2f} | {'Yes' if h.is_green_eligible else 'No'}")
            
            total_consumption += h.units_consumed
            total_solar += h.solar_generation
            total_revenue += h.bill

            if h.units_consumed > highest_consumer.units_consumed:
                highest_consumer = h

            if h.is_green_eligible:
                green_eligible_list.append(h.house_number)

        print("-" * 65)
        print("\n### SUMMARY REPORT")
        print(f"* **Total Households Monitored:** {len(self.households)}")
        print(f"* **Total Energy Consumed:** {total_consumption} units")
        print(f"* **Total Solar Energy Generated:** {total_solar} units")
        print(f"* **Total Municipal Revenue:** ${total_revenue:.2f}")
        print(f"* **Highest Consumer:** House {highest_consumer.house_number} ({highest_consumer.units_consumed} units)")
        print(f"* **Green Incentive Eligible Households:** {', '.join(green_eligible_list) if green_eligible_list else 'None'}")
        print("="*65)


if __name__ == "__main__":
    system = SmartCitySystem()

    num_houses = int(input("Enter number of households: "))

    for i in range(num_houses):
        print(f"\nEnter details for household {i + 1}:")
        h_no = input("House Number: ")
        consumed = float(input("Units Consumed: "))
        solar = float(input("Solar Generation: "))
        system.add_household(h_no, consumed, solar)

    system.generate_report()
