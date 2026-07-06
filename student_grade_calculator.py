student=int(input("enter number of student:"))
for i in range(student):
    print("\n enter student ",i,"details")
    name=input("\n enter student name:")
    mark1=int(input("\n enter mark 1:"))
    mark2=int(input("\n enter mark 2:"))
    mark3=int(input("\n enter mark 3:"))
    total=mark1+mark2+mark3
    avg=total/3
    if (avg>=90):
        grade="A"
    elif(avg>=70):
         grade="B"
    elif(avg>=50):
         grade="C"
    else:
        grade="D"
    print("* student name:",name)
    print("* average:",avg)
    print("* student grade:",grade)
    print("****student",i,"grade calculation is completed****")
