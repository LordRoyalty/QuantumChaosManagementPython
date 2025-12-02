from abc import ABC, abstractmethod
from .exceptions import QuantumCollapseError

# --- Abstract Base Class ---
class QuantumObject(ABC):
    def __init__(self, obj_id, stability, danger_level):
        # Private variables start with '__'
        self.__id = obj_id
        # Limit danger level between 1-10
        self.__danger_level = max(1, min(10, danger_level))
        
        # We use the property setter to assign stability
        # self.stability calls the setter method defined below
        self.stability = stability 

    # --- Encapsulation (Properties) ---
    
    @property
    def id(self):
        return self.__id

    @property
    def danger_level(self):
        return self.__danger_level

    @property
    def stability(self):
        return self.__stability

    @stability.setter
    def stability(self, value):
        if value <= 0:
            self.__stability = 0
            # TRIGGER GAME OVER
            raise QuantumCollapseError(self.__id)
        elif value > 100:
            self.__stability = 100
        else:
            self.__stability = value

    # --- Abstract Method ---
    @abstractmethod
    def analyze(self):
        pass

    def get_status(self):
        # Formatting string
        return f"ID: {self.__id:<10} | Stability: %{self.__stability:<6.2f} | Danger: {self.__danger_level}"


# --- Concrete Classes ---

class DataPacket(QuantumObject):
    def __init__(self, obj_id, stability):
        super().__init__(obj_id, stability, 1)

    def analyze(self):
        self.stability -= 5
        print(f">> {self.id}: Data content read. Systems nominal.")


class DarkMatter(QuantumObject):
    def __init__(self, obj_id, stability):
        super().__init__(obj_id, stability, 5)

    def analyze(self):
        self.stability -= 15
        print(f">> {self.id}: Dark matter analyzed. Radiation spike detected.")

    # Duck Typing: If this method exists, the object is coolable
    def emergency_cooling(self):
        try:
            self.stability += 50
            print(f">> {self.id} cooling initiated! Stability restored.")
        except QuantumCollapseError:
            pass # Cooling shouldn't cause explosion


class AntiMatter(QuantumObject):
    def __init__(self, obj_id, stability):
        super().__init__(obj_id, stability, 10)

    def analyze(self):
        self.stability -= 25
        print(f">> {self.id}: WARNING! Fabric of reality is trembling...")

    def emergency_cooling(self):
        try:
            self.stability += 50
            print(f">> {self.id} emergency intervention! Reaction slowed down.")
        except QuantumCollapseError:
            pass
