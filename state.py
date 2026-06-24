"""
State definition for the Customer Support multi-agent system.
(Exact copy of Cell 4 from the original notebook.)
"""

from typing import TypedDict

             
class State(TypedDict):
    query: str
    category: str
    sentiment: str
    response: str
    resolvable: bool        
    escalate_needed: bool  
    source: str 
    ticket_id:str