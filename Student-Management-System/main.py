import random
while True:
 print("================================================ \n")
 print("          STUDENT MANAGEMENT SYSTEM               \n")
 print("================================================ \n")
 print("1. Create Account \n")
 print("2. Login \n")
 print("3. Forget Password \n")
 print("4. Account Details \n")
 print("5. Logout")
 choice = int(input("enter the choice: "))
 if choice == 1:
  with open("student_data_credentials.txt","a") as student_credentials:
   student_id = random.randint(1000,10000)
   name = input("enter the name: ")
   phone_number = input("enter the phone number: ")
   password = input("enter the password: ")
   print("Successfull Created Account \n")
   student_credentials.write(str(student_id) + ",")
   student_credentials.write(name + ",")
   student_credentials.write(phone_number + ",")
   student_credentials.write(password + "\n")
 elif choice == 2:
  with open("student_data_credentials.txt","r") as student_credentials_login:
   for student_credentials_login_data in student_credentials_login:
    student_credentials_login_data_save = student_credentials_login_data.strip().split(",")
    phone_number = input("enter the phone number: ")
    password = input("enter the password: ")
    if phone_number == student_credentials_login_data_save[2] and password == student_credentials_login_data_save[3]:
      print("     ADMIN DASHBOARD      \n") 
      print("================================================ \n")
      print("1. Add Student \n")
      print("2. View All Students \n")
      print("3. Search Student \n")
      print("4. Update Student \n")
      print("5. Delete Student \n ")
      print("6  Exit \n")
      choice = int(input("enter the choice: "))
      if choice == 1:
       with open("all_student_data.txt", "a") as all_student_data:
        with open("student_data_credentials.txt", "r") as student_credentials_login_data_save:
         for student_credentials in student_credentials_login_data_save:
          student_credentials_1 = student_credentials.strip().split(",")
        student_full_name = input("enter the full name: ")
        student_phone_number = input("enter the phone number: ")
        student_age = input("enter the age: ")
        student_gender = input("enter the gender: ")
        student_course = input("enter the course: ")
        student_skill  = input("enter the your are skill: ")
        student_Semester = input("enter the semester: ")
        student_Admission_Date = input("enter the Admission Date: ")
        student_address  = input("enter the address: ")
        all_student_data.write(student_credentials_1[0] + ",")
        all_student_data.write(student_full_name + ",")
        all_student_data.write(student_phone_number + ",")
        all_student_data.write(student_age + ",")
        all_student_data.write(student_gender + ",")
        all_student_data.write(student_course + ",")
        all_student_data.write(student_skill + ",")
        all_student_data.write(student_Semester + ",")
        all_student_data.write(student_Admission_Date + ",")
        all_student_data.write(student_address + "\n")
      elif choice == 2:
       with open("all_student_data.txt", "r") as all_student_data_view:
        for all_student_data_view_all in all_student_data_view:
         all_student_data_view_all_1 = all_student_data_view_all.strip().split(",")
         student_full_name = input("enter the full name: ")
         phone_number = input("ennter the phone number: ")
         if student_full_name == all_student_data_view_all_1[1] and phone_number == all_student_data_view_all_1[2]:
          print(all_student_data_view_all_1)
         else:
          print("Not Matching Found \n")
      elif choice == 3:
       with open("all_student_data.txt", "r") as all_student_data_search:
        for all_student_data_view_all in all_student_data_search:
         all_student_data_view_all_1 = all_student_data_view_all.strip().split(",")
         student_full_name = input("enter the full name: ")
         phone_number = input("ennter the phone number: ")
         if student_full_name == all_student_data_view_all_1[1] and phone_number == all_student_data_view_all_1[2]:
          print(all_student_data_view_all_1)
         else:
          print("Not Matching Found \n")      
      elif choice == 4:
       phone_no = input("Enter phone number: ")
       otp_gen = random.randint(10000,100000)
       print(otp_gen)
       otp = input("enter the otp: ")
       with open("all_student_data.txt", "r") as file_read_student:
        data = file_read_student.readlines()
       found = False
       with open("all_student_data.txt", "w") as file_write_student:
        for ddd in data:
         data_all = ddd.strip().split(",")
         if phone_no == data_all[2] and otp == str(otp_gen):
          print("Student Found \n")
          student_full_name = input("enter the update full name: ")
          student_phone_number = input("enter the update phone number: ")
          student_age = input("enter the update age: ")
          student_gender = input("enter the update gender: ")
          student_course = input("enter the update course: ")
          student_skill  = input("enter the update your are skill: ")
          student_Semester = input("enter the update semester: ")
          student_Admission_Date = input("enter the update Admission Date: ")
          student_address  = input("enter the update address: ")
          data_all[1] = student_full_name
          data_all[2] = student_phone_number
          data_all[3] = student_age
          data_all[4] = student_gender
          data_all[5] = student_course
          data_all[6] = student_skill
          data_all[7] = student_Semester
          data_all[8] = student_Admission_Date
          data_all[9] = student_address
          found = True
         file_write_student.write(",".join(data_all) + "\n")
      elif choice == 5:
       with open("all_student_data.txt", "r") as file_read_student:
         full_name = input("enter the full name: ")
         phone_no = input("enter the phone: ")
         found = False
         data = file_read_student.readlines()
         with open("all_student_data.txt", "w") as file_write_student: 
          for data_ in data:
           data_all_ = data_.strip().split(",")
           if full_name == data_all_[1] and phone_no == data_all_[2]:
            found = True
            print("Student Deleted Successfully!")         
           else:
              file_write_student.write(",".join(data_all_) + "\n")
         if found == False:
          print("Student Not Found!")
      elif choice == 6:
       break
    else:
       print("Login Failed \n")
 
 elif choice == 3:
    with open("student_data_credentials.txt","r") as all_student:
     ddd = all_student.readlines()
     with open("student_data_credentials.txt","w") as write_all_student:
       phone_number = input("enter the phone number: ")
       otp_gen = random.randint(10000,100000)
       print(otp_gen)
       otp = input("enter the otp: ")
       for data in ddd:
        data_all = data.strip().split(",")
        if phone_number == data_all[2] and otp == str(otp_gen):
         change_password = input("enter the new password: ")
         data_all[3] = change_password
        write_all_student.write(",".join(data_all) + "\n")
       else:
        print("OTP Failed")
 elif choice == 4:
   with open("student_data_credentials.txt","r") as account_details:
    acc_details = account_details.readlines()
    phone_number = input("enter the phone number: ")
    for acc_details_2 in acc_details:
     acc_clean = acc_details_2.strip().split(",")
     print(f"Student Id: {acc_clean[0]}")
     print(f"Full Name: {acc_clean[1]}")
     print(f"Phone_number: {acc_clean[2]}")
 elif choice == 5:
  print("Logout Successfully \n")
  break
     
           





  

            
   