# micro_tasks.py
import json
from micro_agents import (
    stock_agent,
    update_agent,
    predict_agent,
    reorder_agent
)

DB_FILE = "inventory.json"


def load_inventory():
    with open(DB_FILE, "r") as f:
        return json.load(f)


def save_inventory(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=2)


# TASK 1: Stock Analysis
def analyze_stock():
    inv = load_inventory()
    prompt = f"""
Here is the store inventory:
{json.dumps(inv, indent=2)}

Provide:
- Low stock items (<10 qty)
- Healthy items
- Observations
"""
    return stock_agent.run(prompt)


# TASK 2: Update stock
def update_stock(item, qty):
    inv = load_inventory()
    inv[item] = inv.get(item, 0) + qty
    save_inventory(inv)
    return f"Updated {item} → {inv[item]} units"


# TASK 3: Shortage prediction
def predict_shortages():
    inv = load_inventory()
    prompt = f"""
Inventory:
{json.dumps(inv, indent=2)}

Predict which items may run out soon and why.
"""
    return predict_agent.run(prompt)


# TASK 4: Reorder suggestions
def reorder_suggestions():
    inv = load_inventory()
    prompt = f"""
Inventory:
{json.dumps(inv, indent=2)}

Recommend items to reorder:
- Qty needed
- Priority
"""
    return reorder_agent.run(prompt)
