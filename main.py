import random
import sys

# Importing from our custom package 'lib'
from lib.exceptions import QuantumCollapseError
from lib.objects import DataPacket, DarkMatter, AntiMatter

def main():
    print("=== OMEGA SECTOR QUANTUM DATA WAREHOUSE ===")
    
    inventory = [] 

    while True:
        try:
            print("\n--- CONTROL PANEL ---")
            print("1. Add New Object")
            print("2. List Inventory")
            print("3. Analyze Object (Risk!)")
            print("4. Emergency Cooling")
            print("5. Exit")
            
            choice = input("Select Action: ").strip()

            if choice == "1":
                obj_type = random.randint(0, 2)
                obj_id = f"OBJ-{len(inventory) + 100}"
                # Random float between 50 and 100
                start_stab = random.uniform(50, 100)

                try:
                    if obj_type == 0:
                        inventory.append(DataPacket(obj_id, start_stab))
                        print(">> New [Data Packet] added.")
                    elif obj_type == 1:
                        inventory.append(DarkMatter(obj_id, start_stab))
                        print(">> WARNING: [Dark Matter] accepted.")
                    else:
                        inventory.append(AntiMatter(obj_id, start_stab))
                        print(">> DANGER: [Anti Matter] detected in bay!")
                except QuantumCollapseError:
                    pass

            elif choice == "2":
                if not inventory:
                    print(">> Storage is empty.")
                else:
                    print("\n--- Current Inventory ---")
                    for obj in inventory:
                        print(obj.get_status())

            elif choice == "3":
                analyze_id = input("Enter Object ID to Analyze: ").strip()
                # Finding object using generator expression
                found_obj = next((x for x in inventory if x.id.lower() == analyze_id.lower()), None)

                if found_obj:
                    found_obj.analyze() # Risk of explosion here!
                    print(f">> Analysis complete. New Stability: %{found_obj.stability:.2f}")
                else:
                    print(">> Object not found!")

            elif choice == "4":
                cool_id = input("Enter Object ID to Cool: ").strip()
                found_obj = next((x for x in inventory if x.id.lower() == cool_id.lower()), None)

                if found_obj:
                    # DUCK TYPING CHECK
                    # Does the object have 'emergency_cooling' method?
                    if hasattr(found_obj, 'emergency_cooling'):
                        found_obj.emergency_cooling()
                    else:
                        print(">> ERROR: Data Packets cannot be cooled!")
                else:
                    print(">> Object not found!")

            elif choice == "5":
                print("Secure logout initiated. Goodbye.")
                sys.exit()
            
            else:
                print("Invalid input!")

        except QuantumCollapseError as e:
            print("\n##################################################")
            print("SYSTEM FAILURE! EVACUATION PROTOCOL INITIATED...")
            print(f"Error Detail: {e}")
            print("##################################################")
            sys.exit() # End Game
        except Exception as e:
            print(f"Unexpected Error: {e}")

if __name__ == "__main__":
    main()
