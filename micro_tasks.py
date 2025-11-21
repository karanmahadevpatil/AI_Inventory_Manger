# micro_tasks.py
import json
import os
from micro_agents import (
    stock_agent,
    update_agent,
    predict_agent,
    reorder_agent,
    billing_agent
)

DB_FILE = "inventory.json"

# Create empty JSON file if missing
if not os.path.exists(DB_FILE):
    with open(DB_FILE, "w") as f:
        json.dump({}, f)


def load_inventory():
    with open(DB_FILE, "r") as f:
        return json.load(f)


def save_inventory(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2)



# ---------------------------------------------------------
# 1. AI STOCK ANALYSIS (returns JSON ONLY)
# ---------------------------------------------------------
def analyze_stock():
    inv = load_inventory()

    prompt = f"""
The store inventory is:

{json.dumps(inv, indent=2)}

Return STRICT JSON ONLY in this format:

{{
  "low_stock": [
    {{ "item": "Bread", "qty": 7 }}
  ],
  "healthy_stock": [
    {{ "item": "Oil", "qty": 30 }}
  ],
  "observations": "Short note here"
}}

Rules:
- DO NOT return markdown
- DO NOT return explanations
- ONLY return valid JSON as shown
"""

    return stock_agent.run(prompt)



# ---------------------------------------------------------
# 2. UPDATE STOCK
# ---------------------------------------------------------
def update_stock(item, qty):
    inv = load_inventory()
    qty = int(qty)

    inv[item] = inv.get(item, 0) + qty
    save_inventory(inv)

    return f"Updated '{item}' → {inv[item]} units."



# ---------------------------------------------------------
# 3. SHORTAGE PREDICTION (strict JSON)
# ---------------------------------------------------------
def predict_shortages():
    inv = load_inventory()

    prompt = f"""
Inventory:

{json.dumps(inv, indent=2)}

Return STRICT JSON:

{{
  "predictions": [
    {{ "item": "Sugar", "reason": "Demand is rising." }}
  ]
}}
"""
    return predict_agent.run(prompt)



# ---------------------------------------------------------
# 4. REORDER SUGGESTIONS (strict JSON)
# ---------------------------------------------------------
def reorder_suggestions():
    inv = load_inventory()

    prompt = f"""
Inventory:

{json.dumps(inv, indent=2)}

Return STRICT JSON:

{{
  "reorder": [
    {{ "item": "Milk", "recommended_qty": 20, "priority": "High" }}
  ]
}}
"""
    return reorder_agent.run(prompt)



# ---------------------------------------------------------
# 5. SELL ITEMS (strict JSON)
# ---------------------------------------------------------
def sell_items(item, qty):
    inv = load_inventory()
    qty = int(qty)

    if item not in inv:
        return json.dumps({"error": f"Item '{item}' does not exist."})

    if inv[item] < qty:
        return json.dumps({"error": f"Not enough stock! Available: {inv[item]}"})


    inv[item] -= qty
    save_inventory(inv)

    bill_prompt = f"""
Customer purchased:
Item: {item}
Qty: {qty}

Return STRICT JSON:
{{
  "bill": "Thanks for your purchase! You bought {qty} units of {item}."
}}
"""

    return billing_agent.run(bill_prompt)
