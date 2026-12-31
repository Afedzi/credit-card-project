Title: Credit card repayment.

Description: The project seeks to predict if a credit card holder will default payment or not in the future.

Goal: This is purposelly for teaching and mentoring. Over the past few years, I teach entry level staff who join our team machine learning process. I also happen to mentor not only some team members but people outside the work place. Some of whom a undergraduate student studying computer science, mathematics, statistics, economics, finance, etc who want to move machine learning and artificial intellegince after schoo. Mostly, I discard the files I use to teach or explain, and a create new ones when I am taking another person. So I intend to build a simple machine learning project which start from notebooks and ends with dockerization of the entire project. This will help me keep project files and use them in teaching of my mentees.

Steps: The project phases are as follows;
1. Creating of project enviroment using uv
2. Importing of csv data in jupyter notebook
3. Exploring of data and cleaning
4. Data preprocessing using the old approach then use the columntransformer approach.
5. Experiment of models and evaluation using the old approach and later employ mlflow in experiment tracking
6. Create prediction endpoint using Fastapi and validate data using pydantic that users will key-in using to make prediction.
7. Containerize the whole process using docker and push it to my dockerhub account.




## Data Dictionary

### Exploring the variables:

1. __ID__ : ID of each client 

2. __LIMIT_BAL__: Amount of given credit in NT dollars (includes individual and family/supplementary credit) 


3. __SEX__: Gender (1=male, 2=female)

4. __EDUCATION__: (1=graduate school, 2=university, 3=high school, 4=others, 5=unknown, 6=unknown)

5. __MARRIAGE__: Marital status (1=married, 2=single, 3=others)

6. __AGE__: Age in years

7. __PAY_1__: Repayment status in September, 2005 (-2 = No consumption, -1 = paid in full, 0 = use of revolving credit (paid minimum only), 1 = payment delay for one month, 2 = payment delay for two months, ... 8 = payment delay for eight months, 9 = payment delay for nine months and above)

8. __PAY_2__: Repayment status in August, 2005 (scale same as above)

9. __PAY_3__: Repayment status in July, 2005 (scale same as above)

10. __PAY_4__: Repayment status in June, 2005 (scale same as above)

11. __PAY_5__: Repayment status in May, 2005 (scale same as above)

12. __PAY_6__: Repayment status in April, 2005 (scale same as above)

13. __BILL_AMT1__: Amount of bill statement in September, 2005 (NT dollar)

14. __BILL_AMT2__: Amount of bill statement in August, 2005 (NT dollar)

15. __BILL_AMT3__: Amount of bill statement in July, 2005 (NT dollar)

16. __BILL_AMT4__: Amount of bill statement in June, 2005 (NT dollar)

17. __BILL_AMT5__: Amount of bill statement in May, 2005 (NT dollar)

18. __BILL_AMT6__: Amount of bill statement in April, 2005 (NT dollar)

19. __PAY_AMT1__: Amount of previous payment in September, 2005 (NT dollar)

20. __PAY_AMT2__: Amount of previous payment in August, 2005 (NT dollar)

21. __PAY_AMT3__: Amount of previous payment in July, 2005 (NT dollar)

22. __PAY_AMT4__: Amount of previous payment in June, 2005 (NT dollar)

23. __PAY_AMT5__: Amount of previous payment in May, 2005 (NT dollar)

24. __PAY_AMT6__: Amount of previous payment in April, 2005 (NT dollar)

25. __default.payment.next.month__: Default payment (1=yes, 0=no)


*Note: NT is Taiwain Dollars*



