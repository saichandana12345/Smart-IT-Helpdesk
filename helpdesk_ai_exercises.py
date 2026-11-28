
import json

# D1: JSON ticket request
print("\n===== D1: JSON TICKET REQUEST =====")

ticket_json = """
{
    "employee_id": 101,
    "department": "HR",
    "question": "My laptop is connected to Wi-Fi but internet is not working"
}
"""

ticket = json.loads(ticket_json)

print("Employee ID:", ticket["employee_id"])
print("Department:", ticket["department"])
print("Question:", ticket["question"])

response = {
    "employee_id": ticket["employee_id"],
    "detected_category": "Network",
    "suggested_action": "Check Wi-Fi settings, reconnect to the approved network, and contact IT if the issue continues."
}

print("\nJSON Response:")
print(json.dumps(response, indent=4))

# D2: FAQ knowledge base
print("\n===== D2: FAQ KNOWLEDGE BASE =====")

faq = {
    "password reset": "Use the company password reset portal. Never share your password with anyone.",
    "wifi internet": "Check whether Wi-Fi is enabled, reconnect to the approved network, and restart the network adapter. Contact IT if the issue continues.",
    "software access": "Raise an access request through the approved company service desk and include the business reason.",
    "laptop overheating": "Save your work, close unnecessary applications, keep ventilation areas clear and contact IT support if overheating continues.",
    "locked account": "Use the approved account unlock process or contact the IT service desk. Do not share passwords or one-time codes."
}

user_question = input("\nEnter your IT question: ").lower().replace("-", "").replace("wi fi", "wifi")

found = False

for keyword, guidance in faq.items():
    if all(word in user_question for word in keyword.split()):
        print("\nMatching FAQ:", keyword)
        print("Approved Guidance:", guidance)
        found = True
        break

if not found:
    print("I could not find a verified answer. Please contact the IT service desk.")

# D3: Rule-based helpdesk agent
print("\n===== D3: RULE-BASED AGENT WORKFLOW =====")

def helpdesk_agent(question):
    question = question.lower().replace("-", "").replace("wi fi", "wifi")

    if "wifi" in question or "internet" in question or "network" in question:
        category = "Network"
    elif "password" in question or "account" in question or "access" in question or "locked" in question:
        category = "Access"
    elif "laptop" in question or "overheating" in question or "hardware" in question:
        category = "Hardware"
    elif "software" in question or "application" in question:
        category = "Software"
    else:
        category = "Unknown"

    action = "I could not find a verified answer. Please contact the IT service desk."
    status = "Escalate to IT"

    for keyword, guidance in faq.items():
        if all(word in question for word in keyword.split()):
            action = guidance
            status = "Guidance found"
            break

    result = {
        "category": category,
        "action": action,
        "status": status
    }

    return json.dumps(result, indent=4)

agent_question = "My laptop is connected to Wi-Fi but internet is not working"
agent_response = helpdesk_agent(agent_question)

print("\nAgent Question:", agent_question)
print("Agent Response:")
print(agent_response)

# Learning explanation
print("\n===== LEARNING EXPLANATION =====")

print("""
1. JSON: Converts JSON text into Python dictionaries and dictionaries into JSON.
2. FAQ Retrieval: Searches approved guidance using keywords.
3. Rule-Based Agent: Classifies issues and returns suitable guidance.
4. Safety: Uses approved information and escalates unknown issues.
5. LLM Agent: A real AI agent requires an LLM, retrieval, permissions and monitoring.

Note: This is a rule-based demonstration, not a full LLM-powered agent or RAG system.
""")
