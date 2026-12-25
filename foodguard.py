import datetime

def predict_food_safety():
    print("=" * 45)
    print("   FOODGUARD MICRO-AI (FOOD SAFETY TOOL)   ")
    print("=" * 45)
    print("Select Food Category:")
    print("1. Cooked Rice / Pasta / Grains")
    print("2. Dairy Products (Milk, Paneer, Curd)")
    print("3. Meat / Poultry / Eggs")
    print("4. Cut Fruits / Vegetables / Salads")
    
    choice = input("\nEnter choice (1-4): ").strip()
    
    food_map = {
        "1": "Cooked Rice / Grains",
        "2": "Dairy Products",
        "3": "Meat / Poultry / Eggs",
        "4": "Cut Fruits / Vegetables"
    }
    
    if choice not in food_map:
        print("\n[Error] Invalid choice! Please restart and enter 1-4.")
        return

    food_name = food_map[choice]
    
    try:
        temp = float(input("Enter Storage Temperature in °C (e.g., 4 for fridge, 30 for room): "))
        hours = float(input("How many hours has it been stored? (e.g., 5): "))
    except ValueError:
        print("\n[Error] Please enter valid numbers for temperature and hours.")
        return

    # Microbiology Logic: Danger Zone is 5°C to 60°C
    risk_level = "LOW (Safe to Consume)"
    pathogen = "Minimal microbial activity"
    advice = "Food is stored safely. Consume within normal shelf life."
    risk_score = 15

    if 5 <= temp <= 60:
        # Inside Temperature Danger Zone
        if hours >= 4:
            risk_level = "HIGH RISK (Unsafe / Spoiled)"
            risk_score = 90
            if choice == "1":
                pathogen = "Bacillus cereus (Heat-resistant emetic toxin risk)"
                advice = "DO NOT EAT. Reheating will not destroy Bacillus cereus toxins."
            elif choice == "2":
                pathogen = "Staphylococcus aureus & Lactic Acid Bacteria"
                advice = "Discard immediately. High risk of enterotoxin food poisoning."
            elif choice == "3":
                pathogen = "Salmonella spp. & Clostridium perfringens"
                advice = "CRITICAL HAZARD. Discard food; high risk of severe gastroenteritis."
            elif choice == "4":
                pathogen = "E. coli & Listeria monocytogenes"
                advice = "Unsafe to eat raw. Discard to prevent bacterial infection."
        elif 2 <= hours < 4:
            risk_level = "MODERATE RISK (Consume Immediately)"
            risk_score = 55
            pathogen = "Early Mesophilic Bacterial Multiplication"
            advice = "Consume immediately after thorough heating (>75°C) or refrigerate below 4°C."
        else:
            risk_level = "LOW-MODERATE RISK (Safe Window)"
            risk_score = 30
            pathogen = "Lag Phase (Bacteria adapting, slow growth)"
            advice = "Safe for now, but move to refrigerator (<4°C) within 2 hours."
            
    elif temp < 5:
        # Refrigeration / Freezing Zone
        if hours > 72 and choice in ["2", "3"]:
            risk_level = "MODERATE RISK (Psychrotrophic Growth)"
            risk_score = 60
            pathogen = "Listeria monocytogenes & Pseudomonas spp."
            advice = "Check odor and texture carefully; boil/cook thoroughly before use."
        else:
            risk_level = "LOW (Safe - Cold Inhibited)"
            risk_score = 10
            pathogen = "Growth inhibited by low temperature"
            advice = "Safe. Cold temperature slows down microbial enzyme activity."
            
    elif temp > 60:
        # Hot Holding Zone
        risk_level = "LOW (Safe - Thermal Control)"
        risk_score = 15
        pathogen = "Vegetative bacteria destroyed above 60°C"
        advice = "Safe while kept hot above 60°C. Do not let it cool slowly at room temp."

    # Display Output Report
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report = f"""
---------------------------------------------
       MICROBIOLOGICAL SAFETY REPORT
---------------------------------------------
Date & Time     : {timestamp}
Food Item       : {food_name}
Storage Temp    : {temp} °C
Duration        : {hours} Hours
Bio-Risk Score  : {risk_score}/100
Safety Status   : {risk_level}
Primary Pathogen: {pathogen}
Expert Advice   : {advice}
---------------------------------------------
"""
    print(report)

    # Save report to a text file (PGDCA Data Logging Feature)
    with open("food_safety_report.txt", "a") as file:
        file.write(report + "\n")
    
    print("[Success] Report saved to 'food_safety_report.txt'!")

if __name__ == "__main__":
    predict_food_safety()
