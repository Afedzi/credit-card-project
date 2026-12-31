import pickle
from fastapi import HTTPException, FastAPI
from pydantic import BaseModel, Field, computed_field
import numpy as np
import pandas as pd
from typing import Literal, List, Dict, Annotated


#---------------
# Load the model
#---------------
with open("model.pkl", "rb") as file:
    model = pickle.load(file)


# Instantiate fastapi
app = FastAPI()

# Create a pydantic model to test the incoming data input
class InputCheck(BaseModel):

    limit_bal:Annotated[float, Field(..., gt=0, description="The limited account balance below which withdrawal is not allowed.")]
    sex:Annotated[Literal['male', 'female'], Field(..., max_length=6, description="The gender of the account holder")]
    education:Annotated[Literal['other', 'highschool', 'university', 'grad'], Field(..., description="Education level of account holder")]
    marriage:Annotated[Literal['married', 'single', 'others'], Field(..., description="Marital status of account holder")]
    age:Annotated[str, Field(..., description="Age of the account holder" )]
    pay_1:Annotated[Literal["-2 = No consumption", "-1 = paid in full", "0 = use of revolving credit (paid minimum only)",
                            "1 = payment delay for one month," "2 = payment delay for two months", "...", 
                            "8 = payment delay for eight months", "9 = payment delay for nine months and above"], 
                    Field(..., description="Repayment status in September, 2005")]
    
    pay_2:Annotated[Literal["-2 = No consumption", "-1 = paid in full", "0 = use of revolving credit (paid minimum only)",
                            "1 = payment delay for one month," "2 = payment delay for two months", "...", 
                            "8 = payment delay for eight months", "9 = payment delay for nine months and above"], 
                    Field(..., description="Repayment status in August, 2005")]
    
    pay_3:Annotated[Literal["-2 = No consumption", "-1 = paid in full", "0 = use of revolving credit (paid minimum only)",
                            "1 = payment delay for one month," "2 = payment delay for two months", "...", 
                            "8 = payment delay for eight months", "9 = payment delay for nine months and above"], 
                    Field(..., description="Repayment status in July, 2005")]
    pay_4
    pay_5
    pay_6
    bill_amt1
    bill_amt2
    bill_amt3
    bill_amt4
    bill_amt5
    bill_amt6
    pay_amt1
    pay_amt2
    pay_amt3
    pay_amt4
    pay_amt5
    pay_amt6
