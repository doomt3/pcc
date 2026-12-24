age = 21
#message = "Happy" + age + "st Birthday!" TypeError: can only concatenate str (not "int") to str
message = "Happy " + str(age) + "st Birthday!"
print(message)