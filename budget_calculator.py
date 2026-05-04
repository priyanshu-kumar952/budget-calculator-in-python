# Variables first
salary = 30000
rent = 8000
food = 6000
utilities = 4000
entertainment = 2000
travel = 2000
electricity = 2000
grocesery = 2000

# Calculations second
rent_percentage = round((rent/salary)*100,2)
food_percentage = round((food/salary)*100 ,2)
utilities_percentage = round((utilities/salary)*100 ,2)
entertainment_percentage = round((entertainment/salary)*100 ,2)
travel_percentage = round((travel/salary)*100 ,2)
electricity_percentage = round((electricity/salary)*100 ,2)
grocesery_percentage = round((grocesery/salary)*100 ,2)
total_expenses = rent+food+utilities+entertainment+travel+electricity+grocesery
remaining_salary = salary-total_expenses

# Print results
print("total_expenses =",total_expenses) 
print("remaining_salary =",remaining_salary)

#print percentages
print("rent percentage =",rent_percentage,"%")
print("food percentage =",food_percentage,"%")
print("utilities percentage =",utilities_percentage,"%")
print("entertainment percentage =",entertainment_percentage,"%")
print("travel percentage =",travel_percentage,"%")
print("electricity percentage =",electricity_percentage,"%")
print("grocesery percentage =",grocesery_percentage,"%")

