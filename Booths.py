#takes in a number and return a string containing its binary representation as an 8 bit signed number
def toBinary(num):
    binaryNum = ""
    neg = False

    #detect negative numbers
    if num < 0:
        neg = True
        num = abs(num)

    #edge case
    if num == 0:
        return "00000000"

    while(num > 0):
        if num % 2 == 1:    
            binaryNum = "1" + binaryNum
            num -= 1 
        else:
            binaryNum = "0" + binaryNum
        num /= 2
    for i in range(8 - len(binaryNum)):
        binaryNum = "0" + binaryNum
    if neg:
        binaryNum = twosComplement(binaryNum)

    return binaryNum
#takes in a binary string and returns its decimal value
def toDecimal(binaryNum):
    num = 0
    neg = False
    if(binaryNum[0] == "1"):
        neg = True
        binaryNum = twosComplement(binaryNum)

    for i in range(len(binaryNum)):
        num += int(binaryNum[i]) * 2 ** (len(binaryNum) - i - 1)
    if(neg):
        num *= -1
    return num

# takes two binary strings and returns a string that is the binary representation of their sum
def add(num, addTo):
    carry = "0"
    newNum = ""
    size = len(num)

    #extends the sign if one is longer than the other
    if(len(num) > len(addTo)):
        if(addTo[0] == "1"):
            while(len(addTo) < len(num)):
                addTo = "1" + addTo
        else:
            while(len(addTo) < len(num)):
                addTo = "0" + addTo


    for i in range(size):
        if num[size - 1 - i] == "0" and addTo[size - 1 - i] == "0" and carry == "0":
            newNum = "0" + newNum
            carry = "0"
        elif num[size - 1 - i] == "1" and addTo[size - 1 - i] == "0" and carry == "0":
            newNum = "1" + newNum
            carry = "0"
        elif num[size - 1 - i] == "1" and addTo[size - 1 - i] == "1" and carry == "0":
            newNum = "0" + newNum
            carry = "1"
        elif num[size - 1 - i] == "1" and addTo[size - 1 - i] == "0" and carry == "1":
            newNum = "0" + newNum
            carry = "1"
        elif num[size - 1 - i] == "1" and addTo[size - 1 - i] == "1" and carry == "1":
            newNum = "1" + newNum
            carry = "1"
        elif num[size - 1 - i] == "0" and addTo[size - 1 - i] == "1" and carry == "0":
            newNum = "1" + newNum
            carry = "0"
        elif num[size - 1 - i] == "0" and addTo[size - 1 - i] == "1" and carry == "1":
            newNum = "0" + newNum
            carry = "1"
        elif num[size - 1 - i] == "0" and addTo[size - 1 - i] == "0" and carry == "1":
            newNum = "1" + newNum
            carry = "0"
    return newNum

# converts a positive binary number to its twos complement negative version
def twosComplement(num):
    negativeNum =""
    for i in range(len(num)):
        if num[i] == "1":
            negativeNum += "0"
        elif num[i] == "0":
            negativeNum += "1"
    negativeNum = add(negativeNum, "00000001")
    return negativeNum

# Arrithmetic shift right operation
def arrSR(num):
    if num[0] == "1":
        num = "1" + num
    else:
        num = "0" + num
    num = num[:-1]
    return num

def booths(plier, plicand):
    product = "0000000000000000"
    product = add(product, plier)
    pprime = product[:8]
    rest = product[8:]
    product += "0"
    instruct =""
    # Slices off last two digits of product into a new string
    l2sd = product[-2:]
    print(f"{"Iteration":<18} | {"Step":<18} | {"Multiplicand":<18} | {"Product":<18}\n")
    print(f"{"0":<18} | {"Initialize":<18} | {plicand:<18} | {product:<18}\n")

    for i in range(len(plier)):
    
        pprime = product[:8]
        rest = product[8:]
        l2sd = product[-2:]
        if l2sd == "11" or l2sd == "00":
            product = arrSR(product)
            instruct = "No op, Prod >> 1"
            l2sd = product[-2:]
        elif l2sd == "01":
            pprime = add(pprime, plicand)
            instruct = "P'=P'+ MC"
        elif l2sd == "10":
            pprime = add(pprime, twosComplement(plicand))
            instruct = "P'=P'- MC"

        product = pprime + rest
        print(f"{i+1:<18} | {instruct:<18} | {plicand:<18} | {product:<18}\n")
        product = arrSR(product)
        print(f"{i+1:<18} | {"Prod >> 1":<18} | {plicand:<18} | {product:<18}\n")

    #slicing off extra bit
    product = product[:-1]
    print(f"{"Complete":<18} | {"":<18} | {"Final Result":<18} : {product:<18}\n")
    return product



def main():
    num = input("Please enter a number between -128 and +127\n")
    num2 = input("Please enter a second number between -128 and +127\n")
    try:
        num = int(num)
        num2 = int(num2)
    except ValueError:
        print("Please enter a number")
        return 
    if num > 127 or num < -128 or num2 > 127 or num2 < -128:
        print(f"{num} or {num2} is not a valid number")
    else:
        print(f"{num} and {num2} are valid numbers")
        newNum = toBinary(num)
        newNum2 = toBinary(num2)
        print(f"{num} in binary with 8 bits is {newNum}")
        print(f"{newNum} back to decimal is {toDecimal(newNum)}")
        print(f"{num2} in binary with 8 bits is {newNum2}")
        print(f"{newNum2} back to decimal is {toDecimal(newNum2)}")
        print(f"Adding {num2} to {num}...")
        num3 = add(newNum, newNum2)
        print(f"{num} and {num2} added together is {num3} in binary")
        num4 = booths(newNum, newNum2)
        print(f"{newNum} and {newNum2} multiplied is {num4} in binary")
        print(f"{num4} back to decimal is {toDecimal(num4)}. Excpected: {num * num2}")


main()