from pydantic import BaseModel, AnyUrl, Field,EmailStr, model_validator, computed_field
from typing import List, Dict, Optional, Annotated

'''
The computed field is used to get a new field from
the computation of already existing field(s).
'''

# Define a Pydantic model for a user
class Patient(BaseModel):
    # Define the data and their types
    name:str
    email:EmailStr
    linkdin_url:Optional[AnyUrl] = None
    age:int=Field(gt=0, lt=120)
    height:float
    weight:Optional[float] = None
    married:Optional[bool] = None
    allergies:Optional[List[str]] = None
    contact:Optional[Dict[str, str]] = None


    @computed_field
    @property
    def bmi(self) -> float:
        calc_bmi = round(self.weight/self.height**2, 3)
        return calc_bmi

patient_details = {
    'name': 'John',
    'email': 'john@fab.com',
    'age': 36,
    'weight': 69.4, # in kg
    'height': 1.5
}

patients_5 = Patient(**patient_details)
print(patients_5)

sickler = patients_5.model_dump(exclude_unset=True)
print()
print('='*100)
print(sickler)
print()