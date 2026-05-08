try :
     f=open("C:\\Users\\sivar\\OneDrive\\Documents\\PYTHON\\student_registration.txt","r")
     print(f.readlines())
except FileNotFoundError:
     print("the file is not found") 
finally
     print("the code is cleaned and cannot be found")       

