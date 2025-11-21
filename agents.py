from crewai import Agent

stock_analyzer = Agent(
    name="Stock Analysis Agent",
    role="Analyzes the current stock",
    goal="Identify low stock items",
)

shortage_predictor = Agent(
    name="Shortage Predictor Agent",
    role="Predict future shortages",
    goal="Forecast items that may run out soon",
)

reorder_agent = Agent(
    name="Reorder Suggestion Agent",
    role="Suggest how much to reorder",
    goal="Give perfect reorder qty",
)

sales_agent = Agent(
    name="Sales Update Agent",
    role="Update stock on item sale",
    goal="Reduce stock after selling items",
)

final_agent = Agent(
    name="Final Decision Agent",
    role="Combine all results",
    goal="Give final output to user",
)
