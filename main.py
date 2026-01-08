# if and if-else statement in python
from pyscript import display, document



def pos_or_neg(e):
    document.getElementById('output1').innerHTML = ''
    num1 = int(document.getElementById('num1').value) # will get the value from the input field

    if num1 < 74:  # output if its True
        display(f'Average: {num1} ', target='output1')
    else: # output if its False
        display(f'Average: {num1} ', target='output1')

def pos_or_neg(e):
    document.getElementById('output2').innerHTML = ''
    num2 = int(document.getElementById('num2').value) # will get the value from the input field

    if num2 > 74:  # output if its True
        display(f'Passed? {num2} Yes!', target='output2')
    else: # output if its False
        display(f'Failed? {num2} Yes!', target='output2')

