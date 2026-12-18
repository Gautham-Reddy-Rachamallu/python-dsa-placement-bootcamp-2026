class ParkingSystem:

    def __init__(self, big: int, medium: int, small: int):
        self.big=big
        self.medium=medium
        self.small=small

    def addCar(self, carType: int) -> bool:
        if carType==1 and self.big>0:
            self.big=self.big-1
            return True
        elif carType==2 and self.medium>0:
            self.medium=self.medium-1
            return True
        elif carType==3 and self.small>0:
            self.small=self.small-1
            return True
        return False
# NOTE: the last lines of addCar were cut off in the screenshot; the type 2/3 branches and the final
# return False follow the same pattern as the visible lines.
# Time O(1) per call, space O(1). Already optimal.
