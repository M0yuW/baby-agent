from baby_agent import load_config
from baby_agent.agent import Agent
from baby_agent.cli import build_parser
from baby_agent.context import ContextPolicy
from baby_agent.memory import FileMemory
from baby_agent.rag import naive_search
from baby_agent.skill import load_skills


def main() -> None:
    parser = build_parser(__package__ or "chapter")
    args = parser.parse_args()

    config = load_config()
    system_prompt = "You are a helpful coding agent."

    if "ch05" in (__package__ or ""):
        policy = ContextPolicy(max_messages=12)
    else:
        policy = ContextPolicy()

    if "ch06" in (__package__ or "") or "ch08" in (__package__ or "") or "ch09" in (__package__ or ""):
        memory = FileMemory(path=__import__("pathlib").Path(".agent/memory.txt"))
        memory_text = memory.load()
        if memory_text:
            system_prompt += f"\nKnown memory:\n{memory_text}"

    if "ch07" in (__package__ or ""):
        snippets = naive_search(args.workspace, args.query)
        if snippets:
            joined = "\n\n".join(f"[{s.path}]\n{s.content}" for s in snippets)
            system_prompt += f"\nUse retrieval results:\n{joined}"

    if "ch09" in (__package__ or ""):
        skills = load_skills(args.skills_dir)
        if skills:
            names = ", ".join(sorted(skills.keys()))
            system_prompt += f"\nAvailable skills: {names}"

    agent = Agent(config=config, system_prompt=system_prompt, policy=policy)
    answer = agent.run(args.query)
    print(answer)


if __name__ == "__main__":
    main()
