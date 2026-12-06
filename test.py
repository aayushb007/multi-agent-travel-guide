from tools.tavily_tool import tavily_search
from tools.flight_tool import search_flights 
# print(tavily_search("best hotels in india"))

res = search_flights("Plan a 7 days Nepal trip from india")
print(res)