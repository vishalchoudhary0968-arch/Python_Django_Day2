
# Program 1 :  Add employee details: ID, name, email, department and salary


# import json

# def employeeData():
#     Name = input("Enter the name")
#     Age= int(input("enter age"))
#     Department = input("enter department")
    
    
#     employee = {
#         "Name": Name,
#         "Age" : Age,
#         "Department" : Department 
#     }
    
#     with open("employee.json" , "w") as file :
#         json.dump( employee , file , indent=4)
        
#     print("employe added sucssfuly")
    
# employeeData()


# ======================================//==============================


# Program 2 : Save employee details to a JSON file


# import json

# employee = {
#     "ID": 101,
#     "Name": "vishal",
#     "Email": "vishal@gmail.com",
#     "Department": "Ai-Ml",
#     "Salary": 1000
# }

# with open("employeees.json", "w") as file:
#     json.dump(employee, file, indent=4)

# print("Employee details saved successfully!")


# ======================================//==============================

# Program 3 : Read and display all employee details.

# import json

# def view_employee():

#     with open("employee.json", "r") as file:
#         data = json.load(file)

#     print(data)


# view_employee()


# ======================================//==============================

# program 4 : Search for an employee by ID.



# import json
# def search_ely():
#     id = int(input("enter Id : "))
    
#     with open("employee.json" , 'r') as file :
#         data = json.load(file)
        
#         for emp in data :
#             if emp["ID"] == id :
#                 print("employee found")
#                 print(emp)
#                 break
            
#         else  :
#                 print("employee not found")
                
                
# search_ely()




# ======================================//==============================


# Program 5 :• Update an employee department or salary.

# import json

# def update_employee(): 
    
#     id = int(input("Enter id :"))
    
#     with open("employee.json","r") as file:
#         data= json.load(file)
        
#         for emp in data:
#             if emp["ID"] == id :
#                 print( " 1 . for update department")
#                 print( " 2 . for update salary")
                
#                 Choice = int(input("enter 1 or 2 :"))
                
#                 if Choice == 1 :
#                     emp["Department"] = input("enter new departmnet")
                    
#                 elif Choice == 2 :
#                     emp["Salary"] = input("enter new salary")
                    
#                 else :
#                     print("invalid")
                    
#                 with open("employee.json", "w") as file :
#                     json.dump(data , file , indent=4)
                    
#                 print("update successfully")
                
                
                
# update_employee()



# ======================================//==============================


# Program 6 :• Delete an employee   
                
                
                
# import json

# def delete_employee():

#     id = int(input("Enter Employee ID to delete: "))

#     with open("employee.json", "r") as file:
#         data = json.load(file)

#     for emp in data:

#         if emp["ID"] == id:
#             data.remove(emp)
#             print("Employee deleted successfully!")
#             break

#     else:
#         print("Employee not found!")

#     with open("employee.json", "w") as file:
#         json.dump(data, file, indent=4)


# delete_employee()


# ======================================//==============================



import json

def total_employee():

    with open("employee.json", "r") as file:
        data = json.load(file)

    print("Total Employees:", len(data))


total_employee()