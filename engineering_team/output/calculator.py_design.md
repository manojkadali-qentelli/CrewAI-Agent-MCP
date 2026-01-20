```python
# calculator.py

class Calculator:
    def __init__(self):
        """
        Initializes the calculator object, setting up the calculation history and the current input.
        """
        self.history = []
        self.current_input = ""

    def add(self, num1, num2):
        """
        Performs addition of two numbers.

        Args:
            num1 (float): The first number.
            num2 (float): The second number.

        Returns:
            float: The sum of the two numbers.
        """
        return num1 + num2

    def subtract(self, num1, num2):
        """
        Performs subtraction of two numbers.

        Args:
            num1 (float): The first number.
            num2 (float): The second number.

        Returns:
            float: The difference of the two numbers.
        """
        return num1 - num2

    def multiply(self, num1, num2):
        """
        Performs multiplication of two numbers.

        Args:
            num1 (float): The first number.
            num2 (float): The second number.

        Returns:
            float: The product of the two numbers.
        """
        return num1 * num2

    def divide(self, num1, num2):
        """
        Performs division of two numbers, raising an error if division by zero is attempted.

        Args:
            num1 (float): The first number.
            num2 (float): The second number.

        Returns:
            float: The quotient of the two numbers.

        Raises:
            ZeroDivisionError: If the second number is zero.
        """
        if num2 == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return num1 / num2

    def percentage(self, num1, num2):
        """
        Calculates the percentage of `num1` with respect to `num2`.

        Args:
            num1 (float): The first number.
            num2 (float): The second number.

        Returns:
            float: The percentage of `num1` with respect to `num2`.
        """
        return (num1 / num2) * 100

    def power(self, base, exponent):
        """
        Raises `base` to the power of `exponent`.

        Args:
            base (float): The base number.
            exponent (float): The exponent.

        Returns:
            float: The result of raising `base` to the power of `exponent`.
        """
        return base ** exponent

    def square_root(self, num):
        """
        Calculates the square root of `num`.

        Args:
            num (float): The number.

        Returns:
            float: The square root of `num`.

        Raises:
            ValueError: If `num` is negative.
        """
        if num < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return num ** 0.5

    def modulus(self, num1, num2):
        """
        Calculates the modulus of `num1` with respect to `num2`.

        Args:
            num1 (float): The first number.
            num2 (float): The second number.

        Returns:
            float: The modulus of `num1` with respect to `num2`.
        """
        return num1 % num2

    def calculate(self, expression):
        """
        Evaluates a mathematical expression and stores the result in the calculation history.

        Args:
            expression (str): The mathematical expression to evaluate.

        Returns:
            float: The result of the evaluation.
        """
        result = self.evaluate_expression(expression)
        self.history.append((expression, result))
        return result

    def get_history(self):
        """
        Returns the calculation history.

        Returns:
            list: A list of tuples containing the past expressions and their results.
        """
        return self.history

    def clear_input(self):
        """
        Clears the current input.
        """
        self.current_input = ""

    def reset(self):
        """
        Resets the entire calculation state.
        """
        self.history = []
        self.current_input = ""

    def undo(self):
        """
        Undoes the last operation.
        """
        if self.history:
            self.history.pop()

    def evaluate_expression(self, expression):
        """
        Evaluates a mathematical expression following the correct operator precedence (BODMAS / PEMDAS).

        Args:
            expression (str): The mathematical expression to evaluate.

        Returns:
            float: The result of the evaluation.
        """
        # Implement expression evaluation using a library or a custom parser
        pass

    def handle_error(self, error):
        """
        Handles and displays meaningful error messages.

        Args:
            error (Exception): The error to handle.
        """
        # Implement error handling using a library or a custom error handler
        pass
```