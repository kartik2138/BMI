
from state import BMIState
from langgraph.graph import StateGraph, START, END

from node import calculate_bmi, label_bmi, give_suggestion


# Define the conditional routing function

def bmi_condition(state: BMIState):

    category = state['category'].lower()

    if category == "underweight":
        return "underweight"

    elif category == "normal weight":
        return "normal"

    elif category == "overweight":
        return "overweight"

    elif category == "obese":
        return "obese"

    else:
        return "unknown"


def graph_workflow(initial_state):

    graph = StateGraph(BMIState)

    # Define nodes
    graph.add_node("calculate_bmi", calculate_bmi)
    graph.add_node("label_bmi", label_bmi)

    # Separate suggestion nodes
    graph.add_node("underweight_suggestion", give_suggestion)
    graph.add_node("normal_suggestion", give_suggestion)
    graph.add_node("overweight_suggestion", give_suggestion)
    graph.add_node("obese_suggestion", give_suggestion)
    graph.add_node("unknown_suggestion", give_suggestion)

    # Define normal edges
    graph.add_edge(START, "calculate_bmi")
    graph.add_edge("calculate_bmi", "label_bmi")

    # Define conditional edges
    graph.add_conditional_edges(
        "label_bmi",
        bmi_condition,
        {
            "underweight": "underweight_suggestion",
            "normal": "normal_suggestion",
            "overweight": "overweight_suggestion",
            "obese": "obese_suggestion",
            "unknown": "unknown_suggestion"
        }
    )

    # Connect all suggestion nodes to END
    graph.add_edge("underweight_suggestion", END)
    graph.add_edge("normal_suggestion", END)
    graph.add_edge("overweight_suggestion", END)
    graph.add_edge("obese_suggestion", END)
    graph.add_edge("unknown_suggestion", END)

    workflow = graph.compile()

    final_state = workflow.invoke(initial_state)

    return final_state
