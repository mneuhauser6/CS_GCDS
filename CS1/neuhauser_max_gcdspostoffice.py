""""
┌───────────────────────────────────────────────────────────────────────────────────────────────┐
│                                         GCDS Post Office                                      │
├───────────────────────────────────────────────────────────────────────────────────────────────┤
│ Name: Max Neuhauser                                                                           │
| Course: CS2                                                                                   |
│ Log: 1.0 MN                                                                                   |
| Bugs: There are overlapping measurement ranges, there is no lower limit for the package       |
|        conditions, code does not work for a non-numeric input                                 |
│ Description:  source used to find out how to remove leading 0:                                |
| https://stackoverflow.com/questions/53654080/remove-the-leading-zero-before-a-number-in-python|                                                            
└───────────────────────────────────────────────────────────────────────────────────────────────┘
""" 

def get_category(length, height, thickness):
    '''
    Description:
        Calculates what category the users input (whatever they may want to ship) is associated with 
    Args:
        length (float): The length of the piece of mail (in inches)
        height (float): The height of the piece of mail (in inches)
        thickness (float): The thickness of the piece of mail (in inches)
    Return:
        category (string): Corresponding type of piece of mail, dependent on the measurements provided
    '''
    if length >= 3.5 and length <= 4.25 and height >= 3.5 and height <= 6 and thickness >= .007 and thickness <= .016:  # Given parameters for Regular Post Card, Large Post Card, Envelope, Large Envelope, Package, and Large Package are based on USPS mail type specifications
        category = "Regular Post Card"
    elif length >= 4.25 and length <= 6 and height >= 6 and height <= 11.5 and thickness >= .007 and thickness <= .015:
        category = "Large Post Card"
    elif length >= 3.5 and length <= 6.125 and height >= 5 and height <= 11.5 and thickness >= .016 and thickness <= .25:
        category = "Envelope"
    elif length >= 6.125 and length <= 24 and height >= 11 and height <= 18 and thickness >= .25 and thickness <= .5:
        category = "Large Envelope"
    elif length > 24 or height > 18 or thickness > .5:
        size = length + 2*(height + thickness)                                      
        if size <= 84:
            category = "Package"
        elif size <= 130:                                                                                               # Exceeds 84 inches but is less than or equal to 130 inches in size, it is considered a large package
            category = "Large Package"
        else:
            category = "UNMAILABLE"
    else:
        category = "UNMAILABLE"
    
    return category 

def get_distance(zone): 
    '''
    Description:
        Finds the total distance between zip zones that the indicated mail type will travel 
    Args:
        zone (int): The zip code zone
    Returns:
        None: If the zone is invalid, it will print an error message and return None
        zone (int): The corresponding zone number based on the input zip code
    
    '''
    zone = int(zone)                                                                                                    # Converts the input zone to an integer, ensuring that it can be compared to the defined ranges for each zone.
    if zone >= 1 and zone <= 6999:                                                                                      # Parameters for zone 1, zone 2, zone 3, zone 4, zone 5, and zone 6 are based on the USPS zip code zones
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
    Description:
        Calculates the price for sending mail based on its category and the total distance it will travel
    Args:
        category (string): The category of the mail (e.g., "Regular Post Card", "Large Post Card", "Envelope", "Large Envelope", "Package", "Large Package", or "UNMAILABLE")
        total_distance (int): The total distance between the two zip code zones
    Return:
        None: If the package type is UNMAILABLE, it will return None
        price (float): The price for sending the mail
    '''

    price = 0

    if category == "Regular Post Card":
        price = .20 + (.03 * total_distance)                                                                            # Price is calculated by adding the base price of the mail type to the product of the total distance and the cost per zone for that mail type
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
       return None  
    
    return price 

def main():
    count = 0
    while count < 4:                                                                                                    # Allows the user to input data for up to 4 pieces of mail. The loop will continue until the count reaches 4, at which point the program will stop.
        data = input("enter data").split(",")                                                                           # Splits each piece of the user input at the coma
        length = float(data[0])                                                                                         # Each input is converted into a float, meaning that the input will be converted to a floating-point number, which allows for decimal values. This is important for measurements like length, height, and thickness, which may not always be whole numbers.
        height = float(data[1])                                                                                         # Each variable is assigned to a specific measurement based on its position in the input string. The first value corresponds to length, the second to height, the third to thickness, the fourth to zone1, and the fifth to zone2. (index)
        thickness = float(data[2])
        zone1 = float(data[3])
        zone2 = float(data[4])

        category = get_category(length, height, thickness)

        total_distance = abs(get_distance(zone2) - get_distance(zone1))                                                 # Calculates the absolute difference between the two zones to determine the total distance the mail will travel. The abs() function is used to ensure that the distance is always a positive value, regardless of the order of the zones.

        price = get_price(category, total_distance)

        if price is None:                                                                                               # If the return is None, print UNMAILABLE
            print("UNMAILABLE")
        else:
            print(f"{price:.2f}".lstrip("0"))                                                                           # Prints the price with two decimal points and no leading 0. The ":.2f" after price indicates that price should be printed with two decimal values and .lstrip removes the leading 0 through the indicated: ("0")

        count += 1                                                     

main()