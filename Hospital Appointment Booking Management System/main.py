import random
while True:
  print("======== Hospital Appointment Booking Management System =========== \n")
  print("1. Patient Registration \n")
  print("2. Patient Login \n")
  print("3. Admin Login \n")
  print("4. Doctor Login \n")
  print("5. Hospital Information \n")
  print("6. Exit \n")
  choice = int(input("enter the choice: "))
  if choice == 1:
    with open("Hospital Appointment Booking Management System/Patient_data.txt", "a") as patient_data:
      pateint_id = "P" + str(random.randint(100,999))
      full_name = input("enter the Full Name: ")
      Age = input("enter the Age: ")
      Gender = input("enter the Gender: ")
      Phone_Number = input("enter the Phone NUmber: ")
      Email = input("enter the Email: ")
      Address = input("enter the Address: ")
      Blood_Group = input("enter the Blood Group: ")
      Password = input("enter the Password: ")
      patient_data.write(pateint_id + ",")
      patient_data.write(full_name + ",")
      patient_data.write(Age + ",")
      patient_data.write(Gender + ",")
      patient_data.write(Phone_Number + ",")
      patient_data.write(Email + ",")
      patient_data.write(Address + ",")
      patient_data.write(Blood_Group + ",")
      patient_data.write(Password + "\n")
  elif choice == 2:
    with open("Hospital Appointment Booking Management System/Patient_data.txt", "r") as patient_login:
      Phone_Number = input("enter the Phone Number: ")
      Password = input("enter the Passsword: ")
      for patient_login_data in patient_login:
        patient_login_data_save = patient_login_data.strip().split(",")
        if Phone_Number == patient_login_data_save[4] and Password == patient_login_data_save[8]:
          print(f"Welcome, {patient_login_data_save[1]} \n")
          print("1. Book New Appointment \n")
          print("2. View My Appointments \n")
          print("3. Reschedule Appointment \n")
          print("4. Cancel Appointment \n")
          print("5. View Appointment Status \n")
          print("6. View My Profile \n")
          print("7. Logout \n")
          choice = int(input("enter the choice: "))
          if choice == 1:
            appoitment_id = "A" + str(random.randint(100,999))
            Department = input("enter the Department (Cardiology,Dermatology.etc): ")
            with open("Hospital Appointment Booking Management System/Patient_data.txt", "r") as patient_read:
              for patient_read_save in patient_read:
                patient_read_save_ = patient_read_save.strip().split(",")
            with open("Hospital Appointment Booking Management System/Doctor_data.txt", "r") as read_doctor:
              for read_data_doctor in read_doctor:
                read_data_doctor_clean = read_data_doctor.strip().split(",")
                if Department == read_data_doctor_clean[2]:
                  print(read_data_doctor_clean)
              Doctor_id = input("enter the Doctor ID: ")
              Appointment_date = input("enter the Appointment Date: ")
              Available_time_slot = input("enter the Available Time Slot: ")
              Appointment_type = input("enter the Appointment Type: ")
              Reason_for_visit = input("enter the Reason for Visit: ")
              Symptoms = input("enter the Symptoms: ")
              Status = "Pending"
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "a") as appoitment_data:
              appoitment_data.write(appoitment_id + ",")
              appoitment_data.write(patient_read_save_[0] + ",")
              appoitment_data.write(patient_read_save_[1] + ",")
              appoitment_data.write(patient_read_save_[4] + ",")
              appoitment_data.write(Department + ",")
              appoitment_data.write(Doctor_id + ",")
              appoitment_data.write(Appointment_date + ",")
              appoitment_data.write(Available_time_slot + ",")
              appoitment_data.write(Appointment_type + ",")                                          
              appoitment_data.write(Reason_for_visit + ",")
              appoitment_data.write(Symptoms + ",")
              appoitment_data.write(Status + "\n")
          elif choice == 2:
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as appoitment_data_read:
              Phone_Number = input("enter the Phone Number: ")
              for appoitment_data_read_ in appoitment_data_read:
                appoitment_data_read_save = appoitment_data_read_.strip().split(",")
                if Phone_Number == appoitment_data_read_save[3]:
                  print(appoitment_data_read_save)
                else:
                  print("Phone NUmber NOt matched \n")
          elif choice == 3:
              phone_no = input("Enter phone number: ")
              with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_patient_data_read:
                data = file_patient_data_read.readlines()
                with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "w") as file_patient_data_write:
                 for ddd in data:
                  data_all = ddd.strip().split(",")
                  if phone_no == data_all[3]: 
                    date = input("enter the new date: ")
                    time = input("enter the new time: ")
                    data_all[6] = date
                    data_all[7] = time
                  file_patient_data_write.write(",".join(data_all) + "\n")
          elif choice == 4:
           with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_read_student:
            phone_no = input("enter the phone: ")
            found = False
            data = file_read_student.readlines()
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "w") as file_write_student: 
             for data_ in data:
              data_all_ = data_.strip().split(",")
              if phone_no == data_all_[3]:
               found = True
               print("Appointment Cancelled Successfully!")         
              else:
                file_write_student.write(",".join(data_all_) + "\n")
            if found == False:
              print("Appointment Not Found!")
          elif choice == 5:
               Phone_Number = input("enter the Phone Number: ")
               with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as read_appoitment_status:
                 for read_data_ in read_appoitment_status:
                  read_data_save = read_data_.strip().split(",")
                  if Phone_Number == read_data_save[3]:
                    print(read_data_save)  
          elif choice == 6:
            phone_number = input("enter the phone number: ")
            with open("Hospital Appointment Booking Management System/Patient_data.txt", "r") as patient_read:
              for patient_read_save in patient_read:
                patient_read_save_ = patient_read_save.strip().split(",")
                if phone_number == patient_read_save_[4]:
                 print(f"Patient_ID: {patient_read_save_[0]} \n")
                 print(f"Full Name: {patient_read_save_[1]} \n")
                 print(f"Age: {patient_read_save_[2]} \n")
                 print(f"Gender: {patient_read_save_[3]} \n")
                 print(f"Phone Number: {patient_read_save_[4]} \n")
                 print(f"Gmail: {patient_read_save_[5]} \n")
                 print(f"Address: {patient_read_save_[6]} \n")
          elif choice == 7:
            print("Logout successfull .....")
            break
  elif choice == 3:
        print("========== Admin Login =========== \n")
        phone_number = input("enter the phone number: ")
        password = input("enter the password: ")
        with open("Hospital Appointment Booking Management System/admin.txt", "r") as admin_login:
         for admin_login_save in admin_login:
           admin_login_save_ = admin_login_save.strip().split(",")
           if phone_number == admin_login_save_[0] and password == admin_login_save_[1]:
             print("Admin Successfull \n")
             print("1	View All Patients	\n")
             print("2	View All Doctors \n")
             print("3	Add New Doctor \n")
             print("4	Update Doctor Details	Doctor \n")
             print("5	Remove Doctor	Doctor \n")
             print("6	View All Appointments	\n")
             print("7	Pending Appointments \n") 
             print("8	Confirm Appointment \n")	
             print("9	Reject Appointment \n")
             print("10	Cancel Appointment \n")	
             print("11	View Completed Appointments \n")
             print("12	Search Appointment \n")
             print("13	Logout	Admin \n")
             choice = int(input("enter the choice: "))
             if choice == 1:
               count = 0
               with open("Hospital Appointment Booking Management System/Patient_data.txt", "r") as view_all_patients:
                 for view_pateint in view_all_patients:
                   view_pateint = view_pateint.strip().split(",")
                   count += 1
                   print(view_pateint)
               print(f"All Data Count: {count}")
             elif choice == 2:
               count = 0
               with open("Hospital Appointment Booking Management System/Doctor_data.txt", "r") as doctor_all_data:
                 for doctor_view in doctor_all_data:
                   doctor_view = doctor_view.strip().split(",")
                   count += 1
                   print(doctor_view)
               print(f"All Data Count: {count}")  
             elif choice == 3:
              with open("Hospital Appointment Booking Management System/Doctor_data.txt", "a") as doctor_add:
               doctor_id = input("\n enter the doctor id: ")
               doctor_name = input("enter the doctor name: ")
               department = input("enter the department: ")
               qualification = input("enter the qualification: ")
               experience = input("enter the Experience: ")
               specialization = input("enter the specialization: ")
               consultation_fee = input("enter the Consultation Fee: ")
               available_days = input("enter the available days: ")
               Available_time = input("enter the available time: ")
               appointment_duration = input("enter the Appointment Duration: ")
               Status = input("enter the Status: ")
               doctor_add.write(doctor_id + ",")
               doctor_add.write(doctor_name + ",")
               doctor_add.write(department + ",")
               doctor_add.write(qualification + ",")
               doctor_add.write(experience + ",")
               doctor_add.write(specialization + ",")
               doctor_add.write(consultation_fee + ",")
               doctor_add.write(available_days + ",")
               doctor_add.write(Available_time + ",")
               doctor_add.write(appointment_duration + ",")
               doctor_add.write(Status + "\n")     
             elif choice == 4:
              doctor_id = input("enter the doctor id: ")
              with open("Hospital Appointment Booking Management System/Doctor_data.txt", "r") as file_read_doctor:
               data = file_read_doctor.readlines()
               found = False
               with open("Hospital Appointment Booking Management System/Doctor_data.txt", "w") as file_write_doctor:
                for ddd in data:
                 data_all = ddd.strip().split(",")
                 if doctor_id == data_all[0]:
                  doctor_id = input("\n enter the doctor id: ")
                  doctor_name = input("enter the doctor name: ")
                  department = input("enter the department: ")
                  qualification = input("enter the qualification: ")
                  experience = input("enter the Experience: ")
                  specialization = input("enter the specialization: ")
                  consultation_fee = input("enter the Consultation Fee: ")
                  available_days = input("enter the available days: ")
                  Available_time = input("enter the available time: ")
                  appointment_duration = input("enter the Appointment Duration: ")
                  Status = input("enter the Status: ")
                  data_all[0] = doctor_id
                  data_all[1] = doctor_name
                  data_all[2] = department
                  data_all[3] = qualification
                  data_all[4] = experience
                  data_all[5] = specialization
                  data_all[6] = consultation_fee
                  data_all[7] = available_days
                  data_all[8] = Available_time
                  data_all[9] = appointment_duration
                  data_all[10] = Status
                 found = True
              file_write_doctor.write(",".join(data_all) + "\n")
             elif choice == 5:
              with open("Hospital Appointment Booking Management System/Doctor_data.txt", "r") as file_read_doctor:
               doctor_id = input("enter the doctor id: ")
               found = False
               data = file_read_doctor.readlines()
              with open("Hospital Appointment Booking Management System/Doctor_data.txt", "w") as file_write_doctor: 
               for data_ in data:
                 data_all_ = data_.strip().split(",")
                 if doctor_id == data_all_[0]:
                  found = True
                  print("Doctor Deleted Successfully!")         
                 else:
                   file_write_doctor.write(",".join(data_all_) + "\n")
                 if found == False:
                   print("Doctor Not Found!")
             elif choice == 6:
               count = 0
               with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_read_appointment:
                data = file_read_appointment.readlines()
                for data_ in data:
                 data_all_ = data_.strip().split(",")
                 doctor_id = data_all_[5]
                 count += 1
                 print(data_all_)
                 print(f"Total Appointments for Doctor {doctor_id}: {count}")
             elif choice == 7:
               count = 0
               with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_read_appointment:
                data = file_read_appointment.readlines()
                for data_ in data:
                 data_all_ = data_.strip().split(",")
                 if data_all_ == "Pending":
                  count += 1
                  print(data_all_)
                  print(f"Total Appointments for Doctor {doctor_id}: {count}")
             elif choice == 8:
                 phone_number = input("enter the phone number: ")
                 with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_read_appoitment:
                   data = file_read_appoitment.readlines()
                   for all_data in data:
                     all_data_ = all_data.strip().split(",")
                 with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "w") as file_write_appoitment: 
                     if phone_number == all_data_[3]:
                       customer = input("enter the status (Confirm): ")
                       all_data_[11] = customer
                     file_write_appoitment.write(",".join(all_data_) + "\n")
             elif choice == 9:   
                 phone_number = input("enter the phone number: ")
                 with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_read_appoitment:
                   data = file_read_appoitment.readlines()
                   for all_data in data:
                     all_data_ = all_data.strip().split(",")
                 with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "w") as file_write_appoitment: 
                     if phone_number == all_data_[3]:
                       reject = input("enter the status (Reject): ")
                       all_data_[11] = reject
                     file_write_appoitment.write(",".join(all_data_) + "\n")  
             elif choice == 10:
                 phone_number = input("enter the phone number: ")
                 with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_read_appoitment:
                   data = file_read_appoitment.readlines()
                   for all_data in data:
                     all_data_ = all_data.strip().split(",")
                 with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "w") as file_write_appoitment: 
                     if phone_number == all_data_[3]:
                       Cancel = input("enter the status (Cancel): ")
                       all_data_[11] = Cancel
                     file_write_appoitment.write(",".join(all_data_) + "\n")    
             elif choice == 11:
                 phone_number = input("enter the phone number: ")
                 with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_read_appoitment:
                   data = file_read_appoitment.readlines()
                   for all_data in data:
                     all_data_ = all_data.strip().split(",")
                     if phone_number == all_data_[3]:
                       if all_data_[11] == "Confirm":
                         print(all_data_)
             elif choice == 12:
                 phone_number = input("enter the phone number: ")
                 with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_read_appoitment:
                   data = file_read_appoitment.readlines()
                   for all_data in data:
                     all_data_ = all_data.strip().split(",")
                     if phone_number == all_data_[3]:
                        print(all_data_)  
             elif choice == 13:
               print("Logout Successfully.....")
               break
         else:
              print("Login Failed")
  elif choice == 4:      
    with open("Hospital Appointment Booking Management System/doctor_login.txt", "r") as doctor_login:
      phone_number = input("enter the phone number: ")
      password = input("enter the password: ")
      for doctor_login_data in doctor_login:
        doctor_login_data_ = doctor_login_data.strip().split(",")
        if phone_number == doctor_login_data_[0] and password == doctor_login_data_[1]:
          print("=========== Doctor Dashboard ============= \n")
          print("1. View My Profile \n")
          print("2. View All Appointments \n")
          print("3. Pending Appointments \n")
          print("4. Confirm Appointment \n")
          print("5. Reject Appointment \n")
          print("6. View Patient Details \n")
          print("7. View Completed Appointments \n")
          print("8. Logout \n")
          choice = int(input("enter the choice (1-9): "))
          if choice == 1:
           doctor_id = input("enter the doctor id: ")
           with open("Hospital Appointment Booking Management System/Doctor_data.txt", "r") as view_data:
             for view_data_ in view_data:
               view_data_1 = view_data_.strip().split(",")
               if doctor_id == view_data_[0]:
                 print(view_data_1) 
          elif choice == 2:
            doctor_id = input("enter the doctor id: ")
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as view_all_appoitment:
             for view_all_data in view_all_appoitment:
               view_all_data = view_all_data.strip().split(",")
               if doctor_id == view_all_data[5]:
                 print(view_all_data)
          elif choice == 3:
            doctor_id = input("enter the doctor id: ")
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as view_all_appoitment:
             for view_all_data in view_all_appoitment:
               view_all_data = view_all_data.strip().split(",")
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "w") as file_write_appoitment: 
              if doctor_id == view_all_data[5]:
                pending = input("enter the status (Pending): ")
                view_all_data[11] = pending
              file_write_appoitment.write(",".join(view_all_data) + "\n")
          elif choice == 4:
            doctor_id = input("enter the doctor id: ")
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as view_all_appoitment:
             for view_all_data in view_all_appoitment:
               view_all_data = view_all_data.strip().split(",")
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "w") as file_write_appoitment: 
              if doctor_id == view_all_data[5]:
                Confirm = input("enter the status (Confirm): ")
                view_all_data[11] = Confirm
              file_write_appoitment.write(",".join(view_all_data) + "\n")            
          elif choice == 5:
            doctor_id = input("enter the doctor id: ")
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as view_all_appoitment:
             for view_all_data in view_all_appoitment:
               view_all_data = view_all_data.strip().split(",")
            with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "w") as file_write_appoitment: 
              if doctor_id == view_all_data[5]:
                Reject = input("enter the status (Reject): ")
                view_all_data[11] = Reject
              file_write_appoitment.write(",".join(view_all_data) + "\n")
          elif choice == 6:
            phone_number = input("enter the phone number: ")
            with open("Hospital Appointment Booking Management System/Patient_data.txt", "r") as patient_read:
              for patient_read_save in patient_read:
                patient_read_save_ = patient_read_save.strip().split(",")
                if phone_number == patient_read_save_[4]:
                 print(f"Patient_ID: {patient_read_save_[0]} \n")
                 print(f"Full Name: {patient_read_save_[1]} \n")
                 print(f"Age: {patient_read_save_[2]} \n")
                 print(f"Gender: {patient_read_save_[3]} \n")
                 print(f"Phone Number: {patient_read_save_[4]} \n")
                 print(f"Gmail: {patient_read_save_[5]} \n")
                 print(f"Address: {patient_read_save_[6]} \n")
          elif choice == 7:
                 phone_number = input("enter the phone number: ")
                 with open("Hospital Appointment Booking Management System/Appoitment_data.txt", "r") as file_read_appoitment:
                   data = file_read_appoitment.readlines()
                   for all_data in data:
                     all_data_ = all_data.strip().split(",")
                     if phone_number == all_data_[3]:
                       if all_data_[11] == "Confirm":
                         print(all_data_)
          elif choice == 8:
            print("Logout Successfully......")
            break
  elif choice == 5:
    days = "Mondays to Sundays"
    time = "9:00 AM to 10:00 PM"
    Hospital_name = "XYZ Hospital"
    Hospital_Address = "Jama Masjid Delhi"
    Contact_Number = "1234567890"
    Email = "XYZ@gmail.com"
    Website = "XYZ.com"
    print(f"Days: {days} \n")
    print(f"Time: {time} \n")
    print(f"Hosptal Name: {Hospital_name} \n")
    print(f"Hospital Address: {Hospital_Address} \n")
    print(f"Contact Number: {Contact_Number} \n")
    print(f"Email: {Email} \n")
    print(f"Website: {Website} \n")
  elif choice == 6:
    print("Logout Successfully.......")
    break                      

            
            
  
                  



        
      

            
                  
                  
                        


      
