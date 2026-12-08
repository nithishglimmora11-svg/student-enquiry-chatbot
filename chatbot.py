
import json


# Load FAQ data from JSON file
def load_faq():

    with open("faq.json", "r", encoding="utf-8") as file:

        return json.load(file)


# Chatbot response function
def chatbot_response(message):

    message = message.lower().strip()

    faq = load_faq()

    # Check each FAQ category
    for topic, data in faq.items():

        keywords = data["keywords"]

        # Check whether any keyword exists in the message
        if any(keyword in message for keyword in keywords):

            return data["response"]

    # Default response if no keyword matches
    return (
        "Sorry, I could not understand your question. "
        "Please ask about courses, fees, duration, "
        "internships or certificates."
    )
