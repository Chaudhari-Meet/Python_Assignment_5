dict={"Alice":100,"Hema":99}
inp=input("Enter the student's name :")
for key,value in dict.items():
    if(key == inp):
        print(f"{key}'s marks: {value}")
        break
else:
    print("Student not found.")