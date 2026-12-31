from pydantic import BaseModel, AnyUrl, Field,EmailStr, field_validator, model_validator
from typing import List, Dict, Optional, Annotated

'''
Model validator is used to validate multiple fields at the same time.
Unlike field validator which validate only one field at a time, model validator is 
used to combine two or more fields in validating data input/entry.
Note; since model_validator considers more than one field, we don't specify
any field name but a model placeholder for the entire the model.
'''

# Define a Pydantic model for a user
class Patient(BaseModel):
    # Define the data and their types
    name:str
    email:EmailStr
    linkdin_url:Optional[AnyUrl] = None
    age:int=Field(gt=0, lt=120)
    weight:Optional[float] = None
    married:Optional[bool] = None
    allergies:Optional[List[str]] = None
    contact:Optional[Dict[str, str]] = None


    @model_validator(mode='after')
    def validate_emergency_contact(self):
        if self.age > 60 and 'emergency' not in self.contact:
            raise ValueError("If the patient's age is more than 60 then emergency contact is to be provided")
        return self



patient_details = {
    'name': 'John',
    'email': 'john@fab.com',
    'age': 0
}

patients_5 = Patient(**patient_details)
print(patients_5)
