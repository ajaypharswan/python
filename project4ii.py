# list 
state_of_india = ["Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh", "Goa", 
                  "Gujarat", "Haryana", "Himachal Pradesh", "Jammu and Kashmir", "Jharkhand", "Karnataka", 
                  "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", "Mizoram", "Nagaland", 
                  "Odisha", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", "Tripura", "Uttar Pradesh", 
                  "Uttarakhand", "West Bengal", "Andaman and Nicobar", "Chandigarh", "Dadra and Nagar Haveli", 
                  "Daman and Diu", "Lakshadweep", "Delhi", "Puducherry"]
noofstate = len(state_of_india)
print(f"india contain ", state_of_india)
print(f"Number of state in india with uniion teritory", noofstate)
print("i live in state ", state_of_india[27])
#how i seprate them into state and union teritory but in same container no_of_state
#let create a new container
states = ["Andhra Pradesh", "Arunachal Pradesh", "Assam", "Bihar", "Chhattisgarh", 
          "Goa", "Gujarat", "Haryana", "Himachal Pradesh", "Jharkhand", "Karnataka", 
          "Kerala", "Madhya Pradesh", "Maharashtra", "Manipur", "Meghalaya", "Mizoram", 
          "Nagaland", "Odisha", "Punjab", "Rajasthan", "Sikkim", "Tamil Nadu", "Telangana", 
          "Tripura", "Uttar Pradesh", "Uttarakhand", "West Bengal"]
Union_Territories = ["Andaman and Nicobar Islands", "Chandigarh", 
                     "Dadra and Nagar Haveli and Daman and Diu", "Delhi", 
                     "Jammu and Kashmir", "Ladakh", "Lakshadweep", "Puducherry"]
india = [states, Union_Territories] # list contain two list
print(f"state , Union Territories - ", india)