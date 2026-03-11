students = ["Cecilia","Brenda","Sambulo","Mehluli","Musa","Thembe","Fadzai","Thabo","Lungile","Pelagia","Bandile","Aunty"]
Name = input("what is  your name?\n")
if Name in students:
   print ("you are number"+ str(students.index(Name)) + "on the list")
else:
   print ("none of the above")

students[3] = "Bandile"
print(students)

students = ["Cecilia","Brenda","Sambulo","Mehluli","Musa","Thembe","Fadzai","Thabo","Lungile","Pelagia","Bandile","Aunty"]
print("Original list:",students)

students[1]= "Brenda"
print("After change:",students)
