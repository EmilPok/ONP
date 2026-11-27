signs_value = {"+":0, "-":0, "*":1, "/":1}
signs = ["+", "-", "*", "/"]

brackets = ["(", ")"]

num = ""
output = []
stack = []

sta_bracket_idx = []

original_exp = []

last_num = False

result = 0
dev_zero = False

def check_bracket_mul(element, idx):
    global num, last_num
    if idx == 0:
        return False
    if num == "" and original_exp[idx - 1] == ")":
        try:
            if original_exp[idx + 1].isnumeric() or original_exp[idx + 1] == ".":
                Sign("*", idx)
                num += element
                last_num = True
                return True
        except IndexError:
            Sign("*", idx)
            num += element
            last_num = True
            return True
    return False

def Number(element, idx):
    global num, last_num
    if check_bracket_mul(element, idx):
        return

    num += element
    if not last_num:
        last_num = True

def Sign(element, idx):
    global num, last_num
    output.append(num)
    num = ""
    if element == "-" and not last_num:
        if check_bracket_mul(element, idx):
            return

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

def Bracket(element , idx):
    global num, last_num

    if num == "-" and element == "(":
        num += "1"
        Sign("*", idx)


    if element == "(":
        if (last_num or original_exp[idx - 1] == ')') and idx != 0:
            Sign("*", idx)
            last_num = False
        sta_bracket_idx.append(len(stack))
        stack.append(element)
        output.append(num)
        num = ""
        return True

    try:
        for _ in range(len(stack) - sta_bracket_idx[-1]):
            output.append(num)
            num = ""
            if len(stack) - 1 == sta_bracket_idx[-1]:
                stack.pop()
                sta_bracket_idx.pop(-1)
            else:
                output.append(stack.pop())
    except IndexError:
        return False
    return True

def check_float(number):
    if int(number) == number:
        return str(int(number))
    else:
        return str(number)

def Calculate_Result():
    global result, dev_zero
    saved_idx_num_1 = 0
    num_1 = 0
    saved_idx_num_2 = 0
    num_2 = 0
    saved_idx_result = 0
    result = 0
    while True:
        for idx, element in enumerate(output):
            try:
                float(element)
                try:
                    float(output[idx + 1])
                    num_1 = float(element)
                    saved_idx_num_1 = idx
                    saved_idx_result = idx
                except (ValueError, IndexError):
                    num_2 = float(element)
                    saved_idx_num_2 = idx

            except ValueError:
                match element:
                    case "+":
                        result = num_1 + num_2
                    case "-":
                        result = num_1 - num_2
                    case "*":
                        result = num_1 * num_2
                    case "/":
                        try:
                            result = num_1 / num_2
                        except ZeroDivisionError:
                            dev_zero = True
                            return False
                break

        try:
            for _ in range(3):
                try:
                    output.pop(saved_idx_num_1)
                except IndexError:
                    return False
            output.insert(saved_idx_result, check_float(result))

        except ValueError:
            return False


        if len(output) == 1:
            return True

def main():
    global output, num, last_num, dev_zero, original_exp
    output.clear()
    sta_bracket_idx.clear()
    num = ""

    exp = input("Input an expression \n").replace(" ", "")
    original_exp = exp

    valid = True
    last_num = False
    for idx, element in enumerate(exp):
        element = str(element)

        if element == ".":
            if element in num:
                valid = False
                break
            else:
                Number(element, idx)

        elif element.isnumeric():
            Number(element, idx)

        elif element in signs:
            Sign(element, idx)
            last_num = False

        elif element in brackets:
            if not Bracket(element, idx):
                valid = False
                break
            last_num = False
        else:
            valid = False

            break

    output.append(num)

    for _ in range(len(stack)):
        output.append(stack.pop())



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
        if Calculate_Result():
            print("ONP:", ONP)
            print("Result:", check_float(result))
            print()
        else:
            if dev_zero:
                print("You cant divide by zero\n")
                dev_zero = False
            else:
                print("Invalid format of expression\n")


    else:
        print("Invalid format of expression\n")

while True:
    main()