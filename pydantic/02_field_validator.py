from pydantic import BaseModel, Field, field_validator, EmailStr,AnyUrl
from typing import List, Dict, Optional, Annotated


# Define a Pydantic model for a user
class Patient(BaseModel):
    # Define the data and their types
    name:str
    email:EmailStr
    linkdin_url:Optional[AnyUrl] = None
    age:int
    weight:Optional[float] = None
    married:Optional[bool] = None
    allergies:Optional[List[str]] = None
    contact:Optional[Dict[str, str]] = None


    @field_validator('email')
    @classmethod
    def email_validator(cls, value):
        # create a list of email domains
        valid_domain = ['absa.com','ecobank.com','fab.com']
        # split the email using '@' symbol
        domain_name = value.split('@')[-1]
        if domain_name not in valid_domain:
            raise ValueError('Not a valid domain')
        return value

    # Create a validator to accept only names in caps
    @field_validator('name')
    @classmethod
    def upper_case(cls, value):
        if value != value.upper():
            return value.upper()
        return value


# Create a dictionary to hold the information of a patient
patient_details = {
    'name': 'John',
    'email': 'john@fab.com',
    'age': 31
}

# Create an object 'patient_4' of the patient class
patients_4 = Patient(**patient_details)
print(patients_4)