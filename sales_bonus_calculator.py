#Define the input -
sales_per_hour = input("This Month's SPH Goal :")
hours_worked = input("How many hours have you worked :")
current_sales = input("Total Sales ex. 55136.95 :")

#make sure input is proper format( float() ) 
#make inputs a variable
#try and except to quit() incase bad input
try:
    sph = float(sales_per_hour)
    hrswk = float(hours_worked)
    cs = float(current_sales)
except:
    print("Use numbers only")
    quit()

#define the cal to a variable
goal_EOM = sph * 160
goal = sph * hrswk
mb = (sph * 160) * 1.50

b0 = 0.0, "Sorry, You did not earn a bonus"
b1 = 100.0
b2 = 200.0
b3 = 300.0

#-------------------------------------------------------------------------------------#
# input to findout deparment tier Before def func
print("Lets find out if you earned even more money!!")
b_inp = input("Department Tier? 1, 2, 3 or 4? ")
try :
    bi = int(b_inp)
except :
    float(b_inp)
    str(b_inp)
    print("Tier 1, 2, 3, or 4 only! ")

# if logic/conditions
#def dept_tier():
if bi == 1 :
    b0 = 0.0, "Sorry, You did not earn a bonus"
    b1 = 100.0
    b2 = 200.0
    b3 = 300.0
elif bi == 2 :
    b0 = "0.0, Sorry, You did not earn a bonus"
    b1 = b1 * 2
    b2 = b2 * 2
    b3 = b3 * 2
        #print(q)

elif bi == 3 :
    b0 = 0.0, "Sorry, You did not earn a bonus"
    b1 = b1 * 3
    b2 = b2 * 3
    b3 = b3 * 3
        #print(q)

elif bi == 4 :
    b0 = 0.0, "Sorry, You did not earn a bonus"
    b1 = b1 * 4
    b2 = b2 * 4
    b3 = b3 * 4
        #print(q)

def this_month(cs) :
    if 0 <= cs <= goal * .99:
        result = f'Goal(MTD)  -----  Goal(EOM) -----  Goal(Max Bonus)  -----  Current Sales  -----  Bonus\n\n${goal}     -----    ${goal_EOM}    -----     ${mb}      -----   ${cs}     -----  ${b0}'

    elif goal <= cs <= goal * 1.24:
        result = f'Goal(MTD)  -----  Goal(EOM) -----  Goal(Max Bonus)  -----  Current Sales  -----  Bonus\n\n${goal}     -----     ${goal_EOM}    -----     ${mb}      -----   ${cs}    -----  {b1}'

    elif goal * 1.25 <= cs <= goal * 1.49:
        result = f'Goal(MTD)  -----  Goal(EOM) -----  Goal(Max Bonus)  -----  Current Sales  -----  Bonus\n\n${goal}     -----     ${goal_EOM}    -----     ${mb}      -----   ${cs}    -----  {b2}'


    elif 1.49 * goal <= cs:
        result = f'Goal(MTD)  -----  Goal(EOM) -----  Goal(Max Bonus)  -----  Current Sales  -----  Bonus\n\n${goal}     -----    ${goal_EOM}    -----     ${mb}      -----   ${cs}    ----- ${b3}'

    return result
q = this_month(cs)
#print(f' Goal(MTD)  ----- Goal(Max Bonus)  -----  Current Sales  -----  Bonus\n\n{goal}     -----     {mb}         -----   {cs}     -----  {b1}'  )
print(q)









# I fixed this code by reduceing the total amount of line of code and repeat code. below is everything i removed. 
# I also Moved the final input to the top of the def fucn, the reason why is beacase the multiplier for the b1 - b3 variables were not 
# calulation becasue the variable become a tuple -- 
########################################################################################################################

""" def this_montht2(cs) :
    if 0 <= cs <= goal * .99:
        result = "your goal was", goal, "You didn't hit goal, you wrote", cs, b0

    elif goal <= cs <= goal * 1.24:
        result = "your goal was", goal, "max bonus is", mb, "You wrote", cs, "Your bonus is", b1 * 2, "dollars!"

    elif goal * 1.25 <= cs <= goal * 1.49:
        result = "your goal was", goal, "max bonus is", mb, "You wrote", cs, "Your bonus is", b2 * 2, "dollars!"

    elif 1.49 * goal <= cs:
        result = "your goal was", goal, "max bonus is", mb, "You wrote", cs, "Your bonus is", b3 * 2, "dollars!"
    return result
w = this_montht2(cs)

def this_montht3(cs) :
    if 0 <= cs <= goal * .99:
        result = "your goal was", goal, "You didn't hit goal, you wrote", cs, b0

    elif goal <= cs <= goal * 1.24:
        result = "your goal was", goal, "max bonus is", mb, "You wrote", cs, "Your bonus is", b1 * 3, "dollars!"

    elif goal * 1.25 <= cs <= goal * 1.49:
        result = "your goal was", goal, "max bonus is", mb, "You wrote", cs, "Your bonus is", b2 * 3, "dollars!"

    elif 1.49 * goal <= cs:
        result = "your goal was", goal, "max bonus is", mb, "You wrote", cs, "Your bonus is", b3 * 3, "dollars!"
    return result
e = this_montht3(cs)

def this_montht4(cs) :
    if 0 <= cs <= goal * .99:
        result = "your goal was", goal, "You didn't hit goal, you wrote", cs, b0

    elif goal <= cs <= goal * 1.24:
        result = "your goal was", goal, "max bonus is", mb, "You wrote", cs, "Your bonus is", b1 * 4, "dollars!"

    elif goal * 1.25 <= cs <= goal * 1.49:
        result = "your goal was", goal, "max bonus is", mb, "You wrote", cs, "Your bonus is", b2 * 4, "dollars!"

    elif 1.49 * goal <= cs:
        result = "your goal was", goal, "max bonus is", mb, "You wrote", cs, "Your bonus is", b3 * 4, "dollars!"
    return result
r = this_montht4(cs) """

#####################################################
#### i moved all this up to the top of the code######

'''print("Lets find out if you earned even more money!!")
b_inp = input("Department Tier? 1, 2, 3 or 4? ")
try :
    bi = int(b_inp)
except :
    float(b_inp)
    str(b_inp)
    print("Tier 1, 2, 3, or 4 only! ")


if bi == 1 :
    print(q)
elif bi == 2 :
    b0 = 0.0, "Sorry, You did not earn a bonus"
    b1 = b1 * 2
    b2 = b2 * 2
    b3 = b3 * 2
    print(q)

elif bi == 3 :
    b0 = 0.0, "Sorry, You did not earn a bonus"
    b1 = b1 * 3
    b2 = b2 * 3
    b3 = b3 * 3
    print(q)

elif bi == 4 :
    b0 = 0.0, "Sorry, You did not earn a bonus"
    b1 = b1 * 4
    b2 = b2 * 4
    b3 = b3 * 4
    print(q)'''
