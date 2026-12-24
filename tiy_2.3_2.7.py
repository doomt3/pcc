name = "\tLinus Torvalds\n"
message = "Hey dude, dyk " + name + " ?"
print(message)
print(name.upper())
print(name.lower())
print(name.title())
quote = "A computer is like air conditioning - it becomes useless when you open Windows."
message = name.title().lstrip() + ' once said, "' + quote + '"'
print (message)
message = name.title().rstrip() + ' once said, "' + quote + '"'
print(message)
message = name.title().strip() + ' once said, "' + quote + '"'
print(message)


