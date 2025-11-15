import random 
from MyQueues import Queue
q = Queue(10)
for i in range(10):
   name = input("Enter name")
   q.enqueue(name)
q.display()
no_of_passes = int(input("How many passes do u want"))
#n = random.randint(1,no_of_passes)
#print("The number of passes is", n)
while q.size()>1:
    for i in range(no_of_passes):
        potato_passed_player = q.dequeue()
    
        #print(potato_passed_player)
        q.enqueue(potato_passed_player)
        q.display()
    elliminated = q.dequeue()

winner = q.dequeue()  
print("The winner is",winner)  