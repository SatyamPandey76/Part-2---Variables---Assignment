"""
3. Create these with PROPER names:
   - Someone's first name
   - Their age  
   - Whether they have a driving license (True/False)
   - Their monthly salary
   Print all four nicely
"""
name = "XYZ"
age = 21
driving_license = True
monthly_salary = 10000000 

print(name + "\n" + str(age) + "\n" + str(driving_license) + "\n" + str(monthly_salary) )


"""
4. Swap these two WITHOUT a third variable:
   city1 = "Delhi"
   city2 = "Mumbai"
   After swap: city1 should be "Mumbai"
"""

city1 = "Delhi"
city2 = "Mumbai"

city1,city2 = city2,city1
print(city1,city2)
