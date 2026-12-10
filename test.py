from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights 
# print(tavily_search("best hotels in india"))
from backend import run_travel_agent

# res = search_flights("Plan a 7 days Nepal trip from india")
# print(res)

res = run_travel_agent(
    user_input="Plan a 7 days Nepal trip from india",
    thread_id="test_user"
)

print("FINAL RESPONSE:::")
print(res)