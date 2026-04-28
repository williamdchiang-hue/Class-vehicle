#creatw class
class Vehicle:
    #ccreate init method
    def _init_(self, max_speed, mileage):
        
        #bind the arguments
        self.max_speed = max_speed
        self.mileage = mileage
        
#Object creation
modelX = Vehicle(240,18)

#access the variables inside init method
print("Model Max speed:", modelX.max_speed)
print("Model Mileage:", modelX.mileage)