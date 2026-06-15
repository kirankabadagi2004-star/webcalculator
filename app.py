from flask import Flask, render_template, request
import math

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def calculator():
    result = ""
    num1 = ""
    num2 = ""
    operation = ""
    
    if request.method == 'POST':
        try:
            operation = request.form.get('operation')
            num1 = request.form.get('num1', '')
            num2 = request.form.get('num2', '')
            
            # Feature 1: Sum of Multiple Numbers (List)
            if operation == 'sum_list':
                if num1:
                    number_list = [float(x.strip()) for x in num1.split(',') if x.strip()]
                    if number_list:
                        result = sum(number_list)
                    else:
                        result = "Error: No numbers entered"
                else:
                    result = "Error: Enter numbers separated by commas"
            
            # Feature 2: Square Root (Requires only one input)
            elif operation == 'sqrt':
                if num1:
                    n1 = float(num1)
                    if n1 < 0:
                        result = "Error: Negative square root"
                    else:
                        result = math.sqrt(n1)
                else:
                    result = "Error: Missing input"
                    
            # Features 3-8: Standard Two-Number Operations
            else:
                if num1 and num2:
                    n1 = float(num1)
                    n2 = float(num2)
                    
                    if operation == 'add':
                        result = n1 + n2
                    elif operation == 'subtract':
                        result = n1 - n2
                    elif operation == 'multiply':
                        result = n1 * n2
                    elif operation == 'divide':
                        if n2 == 0:
                            result = "Error: Division by zero"
                        else:
                            result = n1 / n2
                    elif operation == 'power':
                        result = n1 ** n2  # Exponentiation
                    elif operation == 'percentage':
                        result = (n1 / 100) * n2  # n1% of n2
                else:
                    result = "Error: Missing inputs"
            
            # Format result cleanly if it's a valid number
            if isinstance(result, (int, float)) and not isinstance(result, str):
                if result.is_integer():
                    result = int(result)
                else:
                    result = round(result, 4) # Limits long decimals to 4 places
                    
        except ValueError:
            result = "Error: Invalid Input"

    return render_template('index.html', result=result, num1=num1, num2=num2, operation=operation)

if __name__ == '__main__':
    app.run(debug=True)