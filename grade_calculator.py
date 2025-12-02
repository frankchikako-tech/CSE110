grade = int(input("What is your grade? "))

if grade>=90:
    if grade< 93:
        print("A-")
    else:
        print("A")
elif grade >= 80:
      if grade >= 87:
           print("B+")
      elif grade < 83:
           print("B-")
      else:
           print("B")     
elif grade >= 70:
      if grade >= 77:
           print("C+")
      elif grade < 73:
           print("C-")
      else:
           print("C")  
elif grade >= 60:
      if grade >= 67:
           print("D+")
      elif grade < 63:
           print("D-")
      else:
           print("D")  
else:
     print("F")

if grade>=70:
     print("Congratulations, you passed the course")
else:
     print("Sorry you fail this course")     



