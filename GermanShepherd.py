class Dog:
    """Base class representing a generic Dog"""
    
    def __init__(self, name, age, color):
        self._name = name  # Encapsulated attribute
        self._age = age
        self._color = color
        self._breed = "Unknown"
    
    # Getter methods (encapsulation)
    def get_name(self):
        return self._name
    
    def get_age(self):
        return self._age
    
    def get_color(self):
        return self._color
    
    def get_breed(self):
        return self._breed
    
    # Setter methods (encapsulation)
    def set_name(self, name):
        if isinstance(name, str) and len(name) > 0:
            self._name = name
    
    def set_age(self, age):
        if isinstance(age, int) and age > 0:
            self._age = age
    
    # Polymorphic method - to be overridden by subclasses
    def move(self):
        return "walking"
    
    def bark(self):
        return "Woof!"
    
    def __str__(self):
        return f"{self._name} ({self._breed}), {self._age} years old, {self._color}"

class GermanShepherd(Dog):
    """Derived class representing a German Shepherd Dog"""
    
    def __init__(self, name, age, color, working_line=False, training_level="basic"):
        # Call parent constructor
        super().__init__(name, age, color)
        
        # German Shepherd specific attributes
        self._breed = "German Shepherd"
        self._working_line = working_line  # True for working line, False for show line
        self._training_level = training_level
        self._energy_level = 10  # Scale of 1-10
    
    # Additional getter methods
    def is_working_line(self):
        return self._working_line
    
    def get_training_level(self):
        return self._training_level
    
    def get_energy_level(self):
        return self._energy_level
    
    # Additional setter methods
    def set_training_level(self, level):
        valid_levels = ["basic", "intermediate", "advanced", "professional"]
        if level.lower() in valid_levels:
            self._training_level = level.lower()
    
    # Override the move method (polymorphism)
    def move(self):
        if self._energy_level > 7:
            return "sprinting"
        elif self._energy_level > 4:
            return "trotting"
        else:
            return "walking"
    
    # German Shepherd specific methods
    def patrol(self):
        if self._working_line:
            return f"{self._name} is patrolling the area vigilantly!"
        else:
            return f"{self._name} is casually exploring the area."
    
    def train(self, hours):
        if hours > 0:
            self._energy_level = max(1, self._energy_level - hours)
            return f"{self._name} trained for {hours} hours. Energy level: {self._energy_level}"
        return "Training time must be positive."
    
    def rest(self, hours):
        if hours > 0:
            self._energy_level = min(10, self._energy_level + hours)
            return f"{self._name} rested for {hours} hours. Energy level: {self._energy_level}"
        return "Rest time must be positive."
    
    # Override bark method
    def bark(self):
        return "DEEP WOOF! (German Shepherd bark)"

# Example usage and demonstration
if __name__ == "__main__":
    # Create German Shepherd instances with unique values
    rex = GermanShepherd("Rex", 3, "black and tan", working_line=True, training_level="advanced")
    luna = GermanShepherd("Luna", 2, "sable", working_line=False, training_level="intermediate")
    max = GermanShepherd("Max", 5, "black", working_line=True, training_level="professional")
    
    # Demonstrate encapsulation
    print("=== ENCAPSULATION DEMONSTRATION ===")
    print(f"Rex's name (via getter): {rex.get_name()}")
    rex.set_name("Rex The Protector")
    print(f"Renamed to: {rex.get_name()}")
    print(f"Energy level: {rex.get_energy_level()}")
    
    print("\n=== POLYMORPHISM DEMONSTRATION ===")
    # Create a list of different dogs
    dogs = [
        Dog("Generic", 4, "brown"),
        rex,
        luna
    ]
    
    for dog in dogs:
        print(f"{dog.get_name()} ({dog.get_breed()}): {dog.move()}")
    
    print("\n=== GERMAN SHEPHERD SPECIFIC BEHAVIOR ===")
    # Test the movement method
    print(f"{rex.get_name()} is: {rex.move()}")
    
    # Demonstrate training and energy effects on movement
    print(f"\n{rex.get_name()} before training - {rex.move()}")
    rex.train(3)
    print(f"After training - {rex.move()}")
    
    rex.rest(5)
    print(f"After resting - {rex.move()}")
    
    # Test working line behavior
    print(f"\nWorking line demonstration:")
    print(rex.patrol())
    print(luna.patrol())
    
    print("\n=== ALL DOGS INFORMATION ===")
    all_dogs = [rex, luna, max]
    for dog in all_dogs:
        print(dog)
        print(f"  Movement: {dog.move()}")
        print(f"  Bark: {dog.bark()}")
        print(f"  Working line: {'Yes' if dog.is_working_line() else 'No'}")
        print(f"  Training level: {dog.get_training_level()}")
        print()
