class Hospital:
    hospitalname="abc"
    
    def __init__(self,patientid,patientname,patientage,dateofjoing,dateofdischarge,doctorappointed,disease):
        self.patientid=patientid
        self.patientname=patientname
        self.patientage=patientage
        self.dateofjoing=dateofjoing
        self.dateofdischarge=dateofdischarge
        self.doctorappointed=doctorappointed
        self.disease=disease
        self.billlist=[]
        self.bill=0
    def display(self):
        print("Patient ID:", self.patientid)
        print("Patient Name:", self.patientname)
        print("Patient Age:", self.patientage)
        print("Joining Date:", self.dateofjoing)
        print("Discharge Date:", self.dateofdischarge)
        print("Doctor:", self.doctorappointed)
        print("Disease:", self.disease)
       
    def addbill(self,billname,amount):
        self.billlist.append({
            "billname":billname,
            "amount":amount
        })
        self.bill+=amount
        print(f"Total bill is:{self.bill}")
        

   
    
       
    
        
patients=[]
   
def add_patient():
    patientid=int(input("Enter the patientid:"))
    patientname=input("Enter the patientname:")
    patientage=int(input("Enter the patientage:"))
    dateofjoing=input("enter joiningdate:")
    dateofdischarge=input("enter dischargedate:")   
    docterappointed=input("Enter the doctorname:")
    disease=input("Enter the disease:")
    pat=Hospital(patientid,patientname,patientage,dateofjoing,dateofdischarge,docterappointed,disease)


    patients.append(pat)

    
def view_patients():
    if not patients:
        print("No patients found.")
        return

    for patient in patients:
        patient.display()
def no_of_patients():
    print(f"No of Patients are{len(patients)}")
def discharge():
    patientid=int(input("Enter the patientid:"))
    for patient in patients:
        if(patient.patientid==patientid):
            patients.remove(patient)
            print("Patient discharged successfully.")
            return
def addbill(): 
    patientid = int(input("Enter the patient id: ")) 
    for patient in patients: 
        if patient.patientid == patientid: 
            billname = input("Enter bill name: ") 
            amount = float(input("Enter bill amount: ")) 
            patient.addbill(billname, amount) 
            return 

    print("Patient not found.")




    
    
    
    print("Patient discharged successfully")
while(True):
    print("\n")
    print("================================")
    print ("HOSPITAL MANAGEMENT SYSTEM")
    print("================================")
    print("1.Add patient")
    print("2.View patients")
    
    print("3.Number of patients")
    print("4.date of discharge")
    print("5.add bill")
    print("6.exit")

    

    choice=int(input("ENter choice: ")) 
    if choice==1:
        add_patient()
    elif choice == 2:
        view_patients()
    
    elif choice==3:
        no_of_patients()
    elif choice==4:
        discharge()
    
    elif choice == 5:
        addbill()
    elif choice == 6:
            print("Thank you")
            break

    else:
        print("Invalid choice")

