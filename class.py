from datetime import date
class Hospital:
    hospitalname="abc"
    
    def __init__(self,patientid,patientname,patientage,dateofjoing,doctorappointed,disease):
        self.patientid=patientid
        self.patientname=patientname
        self.patientage=patientage
        self.dateofjoing=dateofjoing
        self.dateofdischarge=None
        
        self.doctorappointed=doctorappointed
        self.disease=disease
        self.billlist=[]
        self.bill=0
    def display(self):
        print("Patient ID:", self.patientid)
        print("Patient Name:", self.patientname)
        print("Patient Age:", self.patientage)
        print("Date of joining:",self.dateofjoing)
        print("Date of discharge:", self.dateofdischarge)
        print("Doctor:", self.doctorappointed)
        print("Disease:", self.disease)
       
    def addbills(self,billname,amount):
        self.billlist.append({
            "billname":billname,
            "amount":amount
        })
        self.bill+=amount
        print(f"Total bill is:{self.bill}")
    def billamount(self):
        print(f"Total bill is:{self.bill}")
        
patients=[]
dis=[]
   
def add_patient():
    patientid=int(input("Enter the patientid:"))
    patientname=input("Enter the patientname:")
    patientage=int(input("Enter the patientage:"))
    dateofjoing=date.today()
     
    docterappointed=input("Enter the doctorname:")
    disease=input("Enter the disease:")
    pat=Hospital(patientid,patientname,patientage,dateofjoing,docterappointed,disease)
    
     
    patients.append(pat)
    


    
def view_patients():
    if not patients:
        print("No patients found.")
        return

    for patient in patients:
        patient.display()

def viewsinglepatient():
    patid=int(input("Enter Patient id:"))
    if not patients:
        print("Patient not found")
        return
    for patient in patients:
        if(patid==patient.patientid):
            patient.display()
            return
        
def no_of_patients():
    print(f"No of Patients are{len(patients)}")


def discharge():
    patientid=int(input("Enter the patientid:"))
    
    for patient in patients:
        if(patient.patientid==patientid and patient.bill==0):
            patient.dateofdischarge = date.today()
            dis.append(patientid)

            patients.remove(patient)
            print("Date of discharge:", patient.dateofdischarge)
            print("Patient discharged successfully.")
        else:
            print("bill is still pending")
            print("Pending amount:", patient.bill)
            return
    print("Patient not found.")
def addbill(): 
    patientid = int(input("Enter the patient id: ")) 
    for patient in patients: 
        if patient.patientid == patientid: 
            billname = input("Enter bill name: ") 
            amount = float(input("Enter bill amount: ")) 
            patient.addbills(billname, amount) 
            return 

    print("Patient not found.")
def paybill():
    patid=int(input("Enter the patientid:"))
    amounttopay=int(input("Enter the amounttopay:"))
    if not patients:
        print("Patient not found")
        return
    for people in dis:
        if people.patientid == patid:
            print("Patient has been discharged. Cannot pay bill.")
            return
    for patient in patients:
        if(patid==patient.patientid):
            patient.billamount()
            patient.bill-=amounttopay
            print(f"Amount paid: {amounttopay}")
            print(f"amount pending:{patient.bill}")
            return

        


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
    print("6.viewsinglepatient")
    print("7.paybill")
    print("8.exit")

    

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
        viewsinglepatient()
    elif choice == 7:
        paybill()
       
    elif choice == 8:
            print("Thank you")
            break

    else:
        print("Invalid choice")