# Problem 1: Variables and Data Types 
print("=== Problem 1 ===") 
#Here I created and assigned variables
market_name = "Balogun Market"
num_traders = 5000
location_coords  = (6.4541, 3.3947)
is_open_sundays = False

# Printed my output and made use of string formatting to keep my code clean
print(f"Market: {market_name}, Type: {type(market_name)}")
print(f"Traders: {num_traders}, Type: {type(num_traders)}")
print(f"Coordinates: {location_coords}, Type: {type(location_coords)}")
print(f"Open Sundays: {is_open_sundays}, Type: {type(is_open_sundays)}")

# Given the total market daily revenue is 25,000,000 naira, the average would be total revenue divided by number of traders
print(f"Average Daily Revenue per Trader: {25000000 / 5000.0} Naira")
print(" ")
print(" ")


# Problem 2: Lists and Basic Operations 
print("=== Problem 2 ===") 
host_countries = ["Ghana", "Egypt", "Nigeria", "Senegal", "Cameroon"] 

host_countries.append('Ivory Coast') #append adds data to the back of the list

host_countries.insert(1, 'Morocco') #I used the insert function by insering the index I wanted to change and what I wanted there 

host_countries.remove('Senegal') #This removes Senegal from the list

print('The total number of countries are: ',len(host_countries)) #len is a built in function that counts the total number of elements in the data type you feed in

print(sorted(host_countries)) #I used sorted so the original list won't be modified, else I could have used .sort()

print('Every second country: ',host_countries[::2]) #To print every second country fro begnning to end, I skiped the first 2 parameters(start and stop) and proceeded with the step paremeter so it gives every second country.
print(" ")
print(" ")

# Problem 3: Dictionaries
print("=== Problem 3 ===") 
#created the dictionary here
river_data = {  
    "Nile": {"length_km": 6650, "countries": 11}, 
    "Congo": {"length_km": 4700, "countries": 9}, 
    "Niger": {"length_km": 4180, "countries": 5} 
    }
river_data['Zambezi'] = {"length_km" : 2574, "countries": 6} #this automatically creates and add the key "Zambezi"
river_data["Niger"]['countries'] = 6 #  I grabbed the value using indexing and reassingned it to 6

print('All river names: ', end=' ')
#made use of for loops to loop through the keys (river names) print on one line using end
for  i in river_data.keys(): 
    print(i, end =' ')
    
print(f"\nNumber of countries the Congo river flows through: {river_data["Congo"]["countries"]}") #this prints the total number of countries Congo flows through using indexing

to_co_le = 0 #creating the variable for the total combined length
for i in river_data:
    val = river_data[i]['length_km']
    to_co_le += val #adding all values found to the total combined langth varalble

print(f'Total combined length of all rivers in the dictionary: {to_co_le}')

print(" ")
print(" ")
# Problem 4: Loops 
print("=== Problem 4 ===") 

print("=== Part A: For Loops ===")
for i in range(7,8): #starts loop at 7 but omits 8
    for x in range(1,11):
        print(f'{i} * {x} is {i*x}')
print()
for i in "AFRICA":
    print(i)
    
x = 0
for i in range(2,51,2): #since it's even numbers, I start from 2 and keep increasing by 2 using step 2
    # print(i)
    x += i
print("Sum of all even numbers from 1- 50 is: ",x)
print(" ")

print("=== Part B: While Loops ===")
counter = 20
while counter >= 1:
    print(counter)
    counter -= 1 #It keeps reducing the counter till it is less than 1

x = 500
while True: #starts the loop
    if x % 3 == 0 and x % 7 == 0: #it checks if it's divisible by 3 and 7 using the and keyword, prints it and breaks if it fits
        print(f'The next number divisible by 7 and 3 and greater than 500 is: {x}')
        break
    else: # sle it adds 1 and continues
        x += 1

print(" ")
print(" ")

# Problem 5: Conditional Statements
print("=== Problem 5 ===") 
#created the function, it checks for all give conditions and returns an output using the return keyword.
def classify_rainfall(mm):
    if mm > 300:
        return f"{mm}mm: Flood Risk"
    elif 200 <= mm <= 300:
        return f"{mm}mm: Heavy Rain"
    elif 100 <= mm <= 199:
        return f"{mm}mm: Moderate Rain"
    elif 1 <= mm <= 99:
        return f"{mm}mm: Light Rain"
    elif mm == 0:
        return f"{mm}mm: Dry"
    else:
        return "Please enter a suitable value"
    
print(classify_rainfall(350))
print(classify_rainfall(250))
print(classify_rainfall(150))
print(classify_rainfall(50))
print(classify_rainfall(0))

print(" ")
print(" ")

# Problem 6: Functions
print("=== Problem 6 ===") 
print("=== Part A: Basic Function ===")
#Defined my function and fed it with parameters amount and rate
def calculate_exchange(amount, rate):
    res = amount * rate #calculated the rate by mutiplying it
    return float(res) #converts my value to float

print(calculate_exchange(100, 1580))
#c
print(' ')
print("=== Part B: Function with Default Parameters ===")
#defined my function with a default value "NGN" but could also take optioal values
def format_price(amount, currency="NGN"):
    # Using {amount:,} so python takes care of adding the commas for me where neccessary
    return f"{currency} {amount:,}"

print(format_price(5000)) 
print(format_price(200, "GHS"))
print('')
print("=== Part C: Function Returning Multiple Values ===")
lis = [55, 72, 88, 61, 94, 47, 79]
def analyze_scores(scores):
    return(f"The lowest is: {min(scores)} \nThe highest is:{max(scores)} \nThe average is: {sum(scores)/len(scores)}") #returned multiple variable by using the \n moving eleents to the next line.

print(analyze_scores([55, 72, 88, 61, 94, 47, 79]))
print(" ")
print(" ")

# Problem 7: String Operations
print("=== Problem 7 ===") 
proverb = "Slowly, slowly, catches the monkey, African wisdom" 

proverb.upper() #to Convert the string to uppercase 

proverb.split(',') #this wil split it into a list using comma as the separator 

proverb.__contains__('wisdom') #buit in metod to check if the string contains wisdom

proverb.replace('African wisdom', 'African proverb') #used a built in method to replace words

print("There are:" ,proverb.count('o'), "'o's in the proverb string" ) #This is to  Count how many times the letter 'o' appears

print(" ")
print(" ")

# Problem 8:  File Operations
print("=== Problem 8 ===") 
try:
    with open("crops.txt", 'w') as file: #This is to create the file with the following content using thee format: crop_name, country, annual_tonnes
        file.write("Cocoa,Nigeria,320000\n") #file.write writes the string to the file
        file.write("Coffee,Ethiopia,480000\n")
        file.write("Cassava,Ghana,2100000")
        print('File created successfuly')
    with open('crops.txt', 'r') as file: #this opens the file in read mode
        tot = 0
        for f in file:
            print(f.strip()) #uthis outputs the cotend but I used strip to remove the extra spaces it gave
            # print(par)
            
        #Calculating the total
            lis = (f.strip()).split(',') #First, i put all 3 data types in a list
            tot += int(lis[-1]) #here I convert the last data type into a number and add it to the inital total
        print("Successfully read the file and printed")
        print('')
        print("The total annual production across all crops is: ", tot)
        
except FileNotFoundError as em: #handles the error well if the file is not found
    print('Someqthing went wrong: ', em)
    
print(" ")
print(" ")

# Problem 9: List Comprehensions
print("=== Problem 9 ===") 
temperatures = [18, 23, 31, 27, 35, 19, 29, 33, 22, 28] 
fah_list = [(i *(9/5)) +32 for i in temperatures]
print("List in Fahrenheit: ", fah_list)
temp30 = [c for c in temperatures if c > 30]
print("List of only temperatures ablove 30 degrees Celcius: ", temp30)
whole_no = [round(i) for i in temperatures if 20 <= i <=29] #for 20 and 29 inclusive, I used >= and <=
print("Lit of temperatures rounded to whole numbers: ", whole_no)

print(" ")
print(" ")

# Problem 10: Error Handling
print("=== Problem 10 ===") 
try:
    ava_bal, wit_bal = float(input("Enter account balance: ")) , float(input("Enter withdrawal amount: ")) #convert both entries to numbers from strings
    if ava_bal >= wit_bal:
        ava_bal = ava_bal - wit_bal
        print('Transaction Successful! Your acct balance is now:', ava_bal)
    else:
        print(f"Error: Insufficient funds! You cannot withdraw more than your balance.")
    
except ValueError:
    print('Please enter the right values(digits)')

finally:
    print('Transaction attempt completed')