students = ["Cecilia","Brenda","Sambulo","Mehluli","Musa","Thembe","Fadzai","Thabo","Lungile","Pelagia","Bandile","Aunty"]
Name = input("what is  your name?\n")
if Name in students:
   print ("you are number "+ str(students.index(Name)+1) + " on the list")
else:
   print ("none of the above")
   
   students = ["Cecilia","Brenda","Sambulo","Mehluli","Musa","Thembe","Fadzai","Thabo","Lungile","Pelagia","Bandile","Aunty"]
print(students)
students[3] = "Nigel"
print(students)


