from agent import run_agent

if __name__ == "__main__":
    task = """"what is 100*100? how many words in "i love you"? what is the company timing?"""
    answer = run_agent(task)
    print("\n========== FINAL OUTPUT ==========")
    print(answer)