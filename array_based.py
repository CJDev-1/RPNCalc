#Contestant No. 0304, Problem 1

class Stack:
    "Implementation of a stack data structure using an array"
    
    def __init__(self, size, type):
        """Constructor of a stack object"""
        self.size = size
        self.type = type
        self.array = [None for i in range(size)]
        self.index = 0

    def push(self, value):
        """Pushes an item onto the stack"""
        if self.index + 1 < self.size and self.array[self.index] != None:
            self.index += 1
            
        if type(value) == self.type:
            self.array[self.index] = value
        else:
            print("You cannot add a value of a different type to an array-implemented stack.")

    def pop(self):
        """Pops an item off the stack"""
        item = self.array[self.index]
        self.array[self.index] = None
        if self.index - 1 >= 0:
            self.index -= 1

        return item
        

    def get_element_count(self):
        """Getter for number of initialized elements inon stack"""
        return self.index + 1
        

def execute_operator(operator, stack):
    """Executes the calculators for the + - / * operators"""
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
        print("No letters, only operators and numbers please.")
        return None
    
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
    calculator_stack = Stack(10, int)

    test_case = "3 10 5 / - 6 5 * +"

    calculate(test_case, calculator_stack)

    if calculator_stack.pop() == proper_output:
        print("Unit Test Passed!")


def main():
    """The main function or method of the program, runs all the executable code."""
    calculator_stack = Stack(10, int)

    user_input = ""

    while user_input != 'e':

        user_input = input("Welcome to the RPN calculator, a stack based calculator, please enter numbers in first and then enter your operators ('e' to exit).\n")
        
        calculate(user_input, calculator_stack)
    


if __name__ == "__main__":
    unit_test(31)
    main()