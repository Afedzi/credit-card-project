from pydantic import BaseModel, Field, EmailStr,AnyUrl
from typing import List, Dict, Optional, Annotated

# Define a Pydantic model for a user
class Patient(BaseModel):
    # Define the data and their types
    name:str=Field(max_length=100)
    email:Optional[EmailStr] = None
    linkdin_url:Optional[AnyUrl] = None
    age:int=Field(gt=0, lt=151)
    # Use both Annotated and field to add metadata to a data field.
    weight:Annotated[float, Field(gt=0, title="Weight of the patient", description="This is the weight of the patient is measured in kg.")]
    married:Annotated[Optional[bool], Field(default=None, description="Is the patient married or not", examples=[True, False])]
    allergies:Optional[List[str]] = None
    contact:Dict[str, str]

# Create a function that uses the data
def patient_record(patient: Patient):
    name = patient.name
    age = patient.age
    contact = patient.contact
    print(f"{name} who is {age} years and with contact: {contact} has been entered.")

patient_rec = {
    'name':'Kojo',
    'age':33,
    'weight':79.4,
    'allergies':['noise','hate'],
    'contact':{'phone':'+23354489450'}
}
# Instantiate Patient class
patient_1 = Patient(**patient_rec)

# call the patient_record function
patient_record(patient_1)
