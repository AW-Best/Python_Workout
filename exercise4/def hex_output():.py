def hex_output():
    decnum = 0
    hex_num = input("Enter a hexadecimal number: ")
    for  power,digits in enumerate(reversed(hex_num)):
        
        decnum += int(digits, 16) * (16*power)
    
    print (decnum)
hex_output()