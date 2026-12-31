motorcycles = ['honda','yamaha','suzuki']
print(motorcycles)
#motorcycles[0]= 'ducati'
#print(motorcycles)
motorcycles.append('ducati')
print(motorcycles)
motorcycles = []
motorcycles.append('honda')
motorcycles.append('suzuki')
motorcycles.append('yamaha')
print(motorcycles)
motorcycles.insert(0,'ducati')
print(motorcycles)
del motorcycles[0]
print(motorcycles)
popped_motorcycle = motorcycles.pop()
print(popped_motorcycle)
print(motorcycles)
last_owned = popped_motorcycle
print("The last motorcycle i owned was a " + last_owned.title() + ".")
first_owned = motorcycles.pop(0)
print("The first motorcycle i owned was a " + first_owned.title() + ".")
motorcycles = ['honda','yamaha','suzuki','ducati']
#motorcycles.remove('ducati')
print(motorcycles)
too_expensive = 'ducati'
motorcycles.remove(too_expensive)
print(motorcycles)
print("\nA " + too_expensive.title() + " is too expensive for me.")
