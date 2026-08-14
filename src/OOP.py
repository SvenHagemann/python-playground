class Auto:
    """A class representing an automobile.
    Attributes:
        make (str): The manufacturer of the automobile.
        model (str): The model of the automobile.
        year (int): The year the automobile was manufactured.
        wheels (int): The number of wheels the automobile has.
        ps (int): The power output of the automobile's engine.
    """
    def __init__(self, make, model, year, ps, wheels=4):
        self.make = make
        self.model = model
        self.year = year
        self.ps = ps
        self.wheels = wheels

    def get_info(self):
        return f"{self.year} {self.make} {self.model} with {self.ps} PS and {self.wheels} wheels"

    def start_engine(self):
        return f"The {self.get_info()}'s electric motor has started."
    
    def accelerate(self):
        return "⚡ " * int(self.ps/20)

    def stop_engine(self):
        return f"The {self.get_info()}'s electric motor has stopped."
    
###### Vererbung #################################################################

class ElektroAuto(Auto): # "Auto" ist die Superklasse, ElektroAuto ist die Subklasse
    """A class representing an electric automobile, inheriting from the Auto class.
    Attributes:
        battery_capacity (int): The capacity of the electric automobile's battery in kWh.
    """
    # __init__() Methode der Superklasse aufrufen, um die Attribute der Superklasse zu initialisieren
    def __init__(self, make, model, year, ps, battery_capacity, wheels=4):
        super().__init__(make, model, year, ps, wheels)
        self.battery_capacity = battery_capacity # zusätzliches Attribut für Elektroautos

    # get_range() Methode, die die Reichweite des Elektroautos basierend auf der Batteriekapazität berechnet
    def get_range(self):
        """Calculate estimated range based on battery capacity and power efficiency."""
        efficiency = 6  # km per kWh (typical for electric vehicles)
        return self.battery_capacity * efficiency
    
    # start_engine() Methode überschreiben, um eine spezifische Nachricht für Elektroautos auszugeben
    def start_engine(self):
        return f"The {self.get_info()}'s electric motor has started silently."


auto1 = Auto("Toyota", "Camry", 2020, 203)
print(auto1.start_engine())
print(auto1.accelerate())
print(auto1.stop_engine())
print(auto1.wheels)
print(auto1.make)
print(auto1.ps)

elektro_auto = ElektroAuto("Tesla", "Model 3", 2023, 283, 100)
print(elektro_auto.start_engine())
print(elektro_auto.accelerate())
print(elektro_auto.stop_engine())
print(f"Range: {elektro_auto.get_range()} km")
