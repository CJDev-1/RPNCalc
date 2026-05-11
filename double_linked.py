#Contestant No. 0304, Problem 3

class Node:
    """Implementation of a node in a doubly linked list."""

    def __init__(self, data, previous, next):
        self.data = data
        self.previous = previous
        self.next = next


class Stack:
    "Implementation of a stack data structure using an array"
    
    def __init__(self):
        """Constructor of a stack object"""
        self.length = 0
        self.list = Node(None, None, None)

    def push(self, value):
        """Pushes an item onto the stack"""
        
        self.list.next = Node(value, self.list, None)
        self.list = self.list.next
        self.length += 1

    def pop(self):
        """Pops an item off the stack"""
        if self.length != 0:

            item = self.list.data
            self.list = self.list.previous
            self.list.next = None

            self.length -= 1

            return item
        else:
            print("Stack is empty.")
            return None
        

    def get_element_count(self):
        """Getter for number of initialized elements in stack"""
        return self.length
        


def execute_operator(operator, stack):
    """Executes the calculations for the + - / * operators"""
    if stack.get_element_count() < 2:
        print("Not enough numbers in stack")
        return None
    
    
    operand1 = stack.pop()
    operand2 = stack.pop()

    result = 0
    match(operator): # Match statements were implemented in more recent version of Python. They are switch statements.
        case '+':
            result = operand2 + operand1
        case '-':
            result = operand2 - operand1
        case '*':
            result = int(operand2 * operand1)
        case '/':
            result = int(operand2 / operand1)

    stack.push(result)
    print(result)

        
def parse_num(user_num):
    """Parses a char into an integer with error handling"""

    try:
        numeric_output = int(user_num)
        return numeric_output
    except ValueError:
        print("No letters, only operators and numbers please, or make sure that your numbers and operators are seperated by spaces")
        return None
    
def infix_to_postfix(string):
    """Converts infix expressions into postfix expressions"""
    result = ""
    operator = ""
    expression_operator = "" # An operator that acts on the results of smaller expressions of arithmetic,
    #Important for preventing addition of an expression to one operand of the expression
    operand_count = 0 # important for keeping track of when to place operators

    i = 0

    while i < len(string):
        if string[i].isnumeric(): # making sure its a digit
            current_num = ""
            while i < len(string) and string[i] != ' ':
                #While loop until whitespace or end of string in order to make sure that we include every digit of a number.
                current_num += string[i]
                i += 1
            result += current_num + ' '
            operand_count += 1
            
            if operand_count == 2: # we know that we want to place operators after operands in postfix format, and operators only act on two operands.
                result += operator + ' '
                operand_count = 0
                operator = ""
                if expression_operator != "":
                    result += expression_operator + ' '
                    expression_operator = ""
                    operand_count = 1 # an expression is technically an operand once evaluated.

        elif string[i] != ' ':
            if operand_count == 0: # We know that an operator is acting on or will be acting on two smaller expressions if there are no operands
                expression_operator = string[i]
            else:
                operator = string[i] # store operand for later so we can place it in its proper place
        i += 1

    result += expression_operator # in order to make sure that if the string ends in a number, the expressions are properly evaluated
    return result


def calculate(string, stack):
    """Determines when to perform operations, add numbers to the stack, and pop numbers from the stack """
    i = 0

    while i < len(string):

        if string[i] in "+-/*": 
            execute_operator(string[i], stack)

        elif string[i] != ' ' and string[i].isnumeric(): 
            current_num = ""
            while i < len(string) and string[i] != ' ':
                #While loop until whitespace or end of string in order to make sure that we include every digit of a number.
                current_num += string[i]
                i += 1
                    
                   
            current_int = parse_num(current_num)
            stack.push(current_int)
        
        i += 1


def unit_test(proper_output):
    """The function in order to test if the test case given produces the proper output for the problem."""
    calculator_stack = Stack()

    test_case = "5 * 2 + 4 / 2 - 6 + 4 * 8"
    test_case = infix_to_postfix(test_case)
    print(test_case)

    calculate(test_case, calculator_stack)

    if calculator_stack.pop() == proper_output:
        print("Unit Test Passed!")
    else:
        print("Unit Test Failed")

def main():
    """The main function or method of the program, runs all the executable code."""
    calculator_stack = Stack()

    user_input = ""

    while user_input != 'e':

        user_input = input("Welcome to the calculator, please enter in numbers in infix format, such as '3 + 3'. ('e' to exit).\n")
        user_input = infix_to_postfix(user_input)
       
        calculate(user_input, calculator_stack)
    

if __name__ == "__main__":
    unit_test(38)
    main()
