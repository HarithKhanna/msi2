"""
    Doctor's App
    -------------

    # 1. Think of an object 
    Consultation- consultation_id, patient_id, remarks, medicine, followup, created_on

    Patient Has-A fundamental 

    ORM fundamentals

    create table Consultation(
        consultation_id int primary key auto_increment,
        patient_id int, 
        remarks text,
        medicines text,
        followup datetime,
        created_on datetime,
        Foreign key (patient_id) references Patient(patient_id)
    );

"""
import datetime
class Consulation:
    
    def __init__(self, remarks=None, medicine=None, followup=None):
        self.consultation_id=0
        self.patient_id=0
        self.remarks=remarks
        self.medicine=medicine
        self.followup=followup
        self.created_on=datetime.datetime.now()

    def input_consultation_details(self):
        self.remarks=input('Enter Consultation Remarks: ')
        self.medicine=input('Enter Patient Medicines: ')
        self.followup=input('Enter Patient Follow Up (yyyy-mm-dd hh:mm:ss): ')

    def show(self):
        print("~~~~~~~~~~~CONSULTATION~~~~~~~~~~~~~")
        print("Consulation ID: ",  self.consultation_id)
        print("Patient ID: ",  self.patient_id)
        print("Remarks: ",  self.remarks)
        print("Medicine: ",  self.medicine)
        print("Follow Up: ",  self.followup)
        print("Created On: ",  self.created_on)
        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
