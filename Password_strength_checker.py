password=input("Enter Your Password:") #Input From User 
print("Password length:",len(password)) #Display Password Length

symbols = "!@#$%^&*()_+-=[]{}|;:',.<>?/"


#UPPER CASE CHECKING Loop:

has_digit=False  # Default value before checking for Digits.
has_upper= False # Default value before checking for Uppercase Letters.
has_symbol=False # Default value before checking for Symbols.
score=0

for ch in password:
     if ch.isupper():      #UPPER CASE CHECK
          has_upper=True
     if ch.isdigit():      #DIGIT CHECK
         has_digit=True
     if ch in symbols:     #SYMBOl CHECK
          has_symbol=True

 #SCORE CHECK:      
if len(password)>=8:
     score+=1

if has_upper:
     score+=1

if has_digit:
     score+=1

if has_symbol:
     score+=1

#Password stength check:
if score<=1:
     Password_strength="Password Strength: Weak"   
elif score<=3:
     Password_strength="Password Strength: Medium"
else:
     Password_strength="Password Strength: Strong"               




print("UPPERCASE:",has_upper)
print("DIGIT:",has_digit)
print("SYMBOL:",has_symbol)
print("SCORE:",score)
print(Password_strength)



