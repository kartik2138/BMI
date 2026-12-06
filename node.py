
from state import BMIState
from model import Model


# Node 1: Calculate BMI

def calculate_bmi(state: BMIState) -> BMIState:

    weight = float(state['weight_kg'])
    height = float(state['height_m'])

    bmi = weight / (height ** 2)

    state['bmi'] = bmi

    return state


# Node 2: Identify BMI Category

def label_bmi(state: BMIState) -> BMIState:

    bmi = state['bmi']

    prompt = f"""
    Analyse the BMI value {bmi} and return the category.

    Categories:
    - Underweight
    - Normal weight
    - Overweight
    - Obese

    Return only the category name.
    """

    category = Model.invoke(prompt).content[0]['text']

    state['category'] = category.strip()

    return state


# Node 3: Generate Suggestion

def give_suggestion(state: BMIState) -> BMIState:

    category = state['category'].lower().strip()

    if category == "underweight":

        suggestion = "Focus on nutritious, calorie-rich foods and strength training."

    elif category == "normal weight":

        suggestion = "Maintain a balanced diet and regular physical activity."

    elif category == "overweight":

        suggestion = "Focus on portion control, balanced meals and regular exercise."

    elif category == "obese":

        suggestion = "Consider consulting a healthcare professional for a personalised weight-management plan."

    else:

        suggestion = "Please consult a healthcare professional for further guidance."

    state['suggestion'] = suggestion

    return state
