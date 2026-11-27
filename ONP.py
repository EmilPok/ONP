signs_value = {"+":0, "-":0, "*":1, "/":1}
signs = ["+", "-", "*", "/"]

brackets = ["(", ")"]

num = ""
output = []
stack = []

sta_bracket_idx = []

last_num = False

def Sign(element):
    global num

    output.append(num)
    num = ""
    if element == "-" and not last_num:
        num += element
        return

    try:
        if signs_value[stack[-1]] >= signs_value[element]:
            output.append(stack.pop())
            stack.append(element)
        else:
            stack.append(element)
    except (IndexError, KeyError):
        stack.append(element)

def Bracket(element):
    global num

    if element == "(":
        sta_bracket_idx.append(len(stack))
        stack.append(element)

    else:
        for _ in range(len(stack) - sta_bracket_idx[-1]):
            output.append(num)
            num = ""
            if len(stack) - 1 == sta_bracket_idx[-1]:
                stack.pop()
                sta_bracket_idx.pop(-1)
            else:
                output.append(stack.pop())

def check_float(number):
    if int(number) == number:
        return str(int(number))
    else:
        return str(number)

def Calculate_Result():
    num_1 = 0
    num_2 = 0
    saved_idx = 0
    result = 0
    while True:
        for idx, element in enumerate(output):
            try:
                float(element)
                try:
                    float(output[idx + 1])
                    num_1 = float(element)
                    saved_idx = idx
                except (ValueError, IndexError):
                    num_2 = float(element)

            except ValueError:
                match element:
                    case "+":
                        result = num_1 + num_2
                    case "-":
                        result = num_1 - num_2
                    case "*":
                        result = num_1 * num_2
                    case "/":
                        result = num_1 / num_2
                break

        output.remove(check_float(num_1))
        output.remove(check_float(num_2))
        output.remove(element)
        output.insert(saved_idx, check_float(result))

        if len(output) == 1:
            print("Wynik:", check_float(result))
            break

def main():
    global output, num, last_num
    output.clear()
    num = ""

    exp = input("Input an expression \n").replace(" ", "")

    for element in exp:
        element = str(element)

        if element.isnumeric() or element == ".":
            num += element
            last_num = True

        elif element in signs:
            Sign(element)
            last_num = False

        elif element in brackets:
            Bracket(element)
            last_num = False

    output.append(num)

    for _ in range(len(stack)):
        output.append(stack.pop())


    valid = True
    for _ in output:
        if "" in output:
            output.remove("")
        elif "(" in output or ")" in output:
            valid = False
            break
        else:
            break

    ONP = " ".join(output)

    if valid:
        print("ONP:", ONP)

        Calculate_Result()

    else:
        print("Invalid format of expression")

while True:
    main()