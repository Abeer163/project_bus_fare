class vehicle:
    def __init__(self,seating,maintenance,full_fare):
        self.seating = seating
        self.maintenance = maintenance
        self.full_fare = full_fare
class bus(vehicle):
ob = bus(50,500,5500)
full_fare = 50 * 100 + 500
print("the bus has ",ob.seating "seats")
print("the maintenance of the bus is ",ob.maintenance)
print("this ,eans the full fair is ",ob.full_fare)