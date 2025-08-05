class vehicle:
    def __init__(self,speed,mileage):
        self.speed= speed
        self.mileage=mileage
class bus(vehicle):
    pass
school=bus(180,12)
print(school.speed)
print(school.mileage)