guests = ['Mr. Camus','Mr. Nietzsche','Diogenes the Dog']
invitation = ", you are formally invited to dinner at my house."
print(guests[0] + invitation)
print(guests[1] + invitation)
print(guests[2] + invitation)
print("Unfortunately, " + guests[-1] + " couldn't make it cause he don't give a shit.")
guests[-1] = 'Mr. Gandhi'
print(guests[0] + invitation)
print(guests[1] + invitation)
print(guests[2] + invitation)
print("\nTo all invited to the dinner, we have found a bigger table in my attic so we will invite 3 more people, make it interesting yk.")
guests.insert(0,'Mr. Harris')
guests.insert(2, 'Mr. Nujabes')
guests.append('Mr. Tolkien')
print(guests)
print(guests[0] + invitation)
print(guests[1] + invitation)
print(guests[2] + invitation)
print(guests[3] + invitation)
print(guests[4] + invitation)
print(guests[5] + invitation)
print("SOO i did find a new table but my pantry can't support the seats, 2 people only, if you're on the list, you'll know.")
uninvitation = ", you are formally uninvited to dinner at my house."
message = "The number of people now invited are: "
uninvited = guests.pop()
print(uninvited + uninvitation)
print(message + str(len(guests)))
uninvited = guests.pop()
print(uninvited + uninvitation)
print(message + str(len(guests)))
uninvited = guests.pop()
print(uninvited + uninvitation)
print(message + str(len(guests)))
uninvited = guests.pop()
print(uninvited + uninvitation)
print(message + str(len(guests)))
still_invited = ", you are still invited, be happy for a free meal."
print(guests[-1] + still_invited)
print(guests[-2] + still_invited)
del guests[-1]
del guests[-1]
print(guests)