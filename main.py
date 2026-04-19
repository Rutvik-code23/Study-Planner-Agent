from agents.planner import planner_agent
from agents.scheduler import scheduler_agent
from agents.critic import critic_agent
from agents.improver import improver_agent

def format_response(text, max_lines=50):
    """Clean and limit response length"""
    lines = text.split('\n')
    cleaned = [line for line in lines if line.strip()][:max_lines]
    return '\n'.join(cleaned)

if __name__ == "__main__":
    topic = input("Enter topic: ")

    print("\n🧠 Planning...")
    subtopics = planner_agent(topic)
    subtopics = format_response(subtopics, max_lines=10)

    print("\n⏱ Scheduling...")
    plan = scheduler_agent(subtopics)
    plan = format_response(plan, max_lines=15)

    print("\n🔍 Critiquing...")
    critique = critic_agent(plan)
    critique = format_response(critique, max_lines=10)

    print("\n🔁 Improving...")
    final_plan = improver_agent(plan, critique)
    final_plan = format_response(final_plan, max_lines=20)

    print("\n📌 FINAL STUDY PLAN:\n")
    print(final_plan)