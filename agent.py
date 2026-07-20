from tools import TOOL_DESCRIPTIONS, TOOLS
from prompts import SYSTEM_PROMPT
from llm import  call_llm
import time

def parse_response(response:str):
    if 'Final Answer:' in response:
        final_answer = response.split('Final Answer:')[1].strip()
        return {
            "type" : "final",
            "content" : final_answer
        }
    action = None
    action_input = None
    for line in response.splitlines():
        clean_line = line.strip()
        if clean_line.startswith("Action:"):
            action = clean_line.replace("Action:","",1).strip()
        elif clean_line.startswith("Action Input:"):
            action_input = clean_line.replace("Action Input:","",1).strip()
    
    if action:
        return {
            "type" : "action",
            "tool" : action,
            "input" : action_input or ""
        }
    return {
        "type" : "unknown",
        "content" : response
    }

def run_agent(user_input,max_agent_steps= 10):
    messages = []
    messages.append({"role" : "system","content" : SYSTEM_PROMPT.format(tools = TOOL_DESCRIPTIONS)})
    messages.append({"role" : "user","content" : user_input}) 
    for step in range(max_agent_steps):
        print(f"\n========== STEP {step + 1} ==========")
        time.sleep(1.5)
        response = call_llm(messages)
        print("\nAI Agent Response:")
        print(response)
        parsed = parse_response(response) 
        if parsed["type"] == 'final':
            return parsed["content"]
        if parsed["type"] == "action":
            tool_name = parsed["tool"]
            tool_input = parsed["input"]
            print(f"\nTool Selected: {tool_name}")
            print(f"Tool Input: {tool_input}")
            if tool_name not in TOOLS:
                observation = f"Tool '{tool_name}' not found. Please use only available tools."
            else:
                observation = TOOLS[tool_name](tool_input)
            print(f"Observation: {observation}")
            messages.append({
                "role" : "assistant",
                "content" : response
            })
            messages.append({
                "role":"user",
                "content":f"Observation: {observation}"
            })
            continue
        if parsed['type'] == 'unknown':
            retry_message = """
                Your previous response did not follow the required format.
                Use either:
                Thought: ...
                Action: tool_name
                Action Input: ...
                Or:
                Final Answer: ...
                """
            messages.append({
                "role" : "assistant",
                "content" : response
            })
            messages.append({
                "role" : "user",
                "content" : retry_message
            })
    return "Agent stopped because max steps were reached."
            


