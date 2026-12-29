# write a class train which has methods to book ticket,get status (no. of seats ) and fet fare information of train running under Indian railways.

from random import randint

class Train:

    def __init__(self,trainNo):
        self.trainNo = trainNo

    def Book(self,trainNo,fro,to):
        print(f"Ticket is booked in train no: {self.trainNo} from {fro} to {to}")

    def getStatus(self):
        print(f"Train no: {self.trainNo} is running on time ")

    def getFare(self, fro ,to):
        print(f"Ticket fare in train no: {self.trainNo} from {fro} to  {to} is {randint(222,555)}")

t = Train(123999)
t.Book("Rampur","Delhi")
t.getStatus
t.getFare("Rampur","Delhi")
