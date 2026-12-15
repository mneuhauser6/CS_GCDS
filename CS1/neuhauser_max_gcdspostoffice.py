""""
┌───────────────────────────────────────────────────────────────────────────┐
│                                 GCDS Post Office                          │
├───────────────────────────────────────────────────────────────────────────┤
│ Name: Max Neuhauser                                                       │
| Course: CS2                                                               |
│ Log: 1.0 MN                                                               |
| Bugs:                                                                     │
│ Description:  source used to find out how to remove leading 0: https://stackoverflow.com/questions/53654080/remove-the-leading-zero-before-a-number-in-python                                                             |
└───────────────────────────────────────────────────────────────────────────┘
""" 

def get_category(length, height, thickness):
    '''
    
    '''
    if length >= 3.5 and length <= 4.25 and height >= 3.5 and height <= 6 and thickness >= .007 and thickness <= .016:
        category = "Regular Post Card"
    elif length >= 4.25 and length <= 6 and height >= 6 and height <= 11.5 and thickness >= .007 and thickness <= .015:
        category = "Large Post Card"
    elif length >= 3.5 and length <= 6.125 and height >= 5 and height <= 11.5 and thickness >= .016 and thickness <= .25:
        category = "Envelope"
    elif length >= 6.125 and length <= 24 and height >= 11 and height <= 18 and thickness >= .25 and thickness <= .5:
        category = "Large Envelope"
    elif length > 24 or height > 18 or thickness > .5:
        size = length + 2*(height + thickness)           # CHECK IF THESE CALCULATIONS ARE CORRECT
        if size <= 84:
            category = "Package"
        elif size <= 130:
            category = "Large Package"
        else:
            category = "UNMAILABLE"
    else:
        category = "UNMAILABLE"
    
    return category 

def get_distance(zone): # DO IT SO THAT DISTANCE ONLY TAKES IN ZONE AND THEN RUNS THROUGH THE CODE TWICE (DEPENDING ON IF ITS Z1 OR Z2) AND THEN IN MAIN YOU DO Z2 - Z1
    '''

    '''
    zone = int(zone)
    if zone >= 1 and zone <= 6999:
        zone = 1
    elif zone >= 7000 and zone <= 19999:
        zone = 2
    elif zone >= 20000 and zone <= 35999:
        zone = 3
    elif zone >= 36000 and zone <= 62999:
        zone = 4
    elif zone >= 63000 and zone <= 84999:
        zone = 5
    elif zone >= 85000 and zone <= 99999:
        zone = 6
    else:
        print("Invalid zone. Please enter a valid zone (e.g., 00001-99999).")
        return None 

    return zone 

def get_price(category, total_distance):
    '''

    '''

    price = 0

    if category == "Regular Post Card":
        price = .20 + (.03 * total_distance)
    elif category == "Large Post Card":
        price = .37 + (.03 * total_distance)
    elif category == "Envelope":
        price = .37 + (.04 * total_distance)
    elif category == "Large Envelope":
        price = .60 + (.05 * total_distance)
    elif category == "Package":
        price = 2.95 + (.25 * total_distance)
    elif category == "Large Package":
        price = 3.95 + (.35 * total_distance)
    elif category == "UNMAILABLE":
        print("UNMAILABLE") # DONT RETURN A PRICE FOR UNMAILABLE. CHECK IF THIS SATISFIES THAT REQUIREMENT 
    
    return price 

def main():
    count = 0
    while count < 4:
        data = input("enter data").split(",")
        length = float(data[0])
        height = float(data[1])
        thickness = float(data[2])
        zone1 = float(data[3])
        zone2 = float(data[4])

        category = get_category(length, height, thickness)

        total_distance = abs(get_distance(zone2) - get_distance(zone1))

        price = get_price(category, total_distance)
        print(price)   

        count += 1                                                     # .lstrip("0") --> find out where you should place this to remove the leading 0

main()

















# SEARCH UP: "number format in currency for python"
    # length, height, thickness, zone1, zone2 = input("please enter the length, height, thickness, zone 1, and zone 2 of your object in that exact order: ").split()
   
     # input("please enter the zone you are sending from where you wish to send it to (eg. 02893, 08516): ")