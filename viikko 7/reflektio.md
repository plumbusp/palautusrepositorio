At the start of the course, AI was a black box to me. I thought you just prompt it and get a result, and the most you can do is try to write a better prompt.
I already knew we were supposed to make plans and documents about how AI is used, but I didn't really understand why or how.
That changed a lot during the course. I learned to judge my own skills more honestly, and I got better at prompting: when it makes sense to write a big, detailed prompt, and when to rely
instead on the general instructions
I give the agent and the data I put in them. The biggest realisation was that AI needs structure and a precise understanding of what I'm trying to do. When the logic, the design principles
and the project structure are already in place, AI helps a lot. Instead of writing everything by hand, I can ask the agent to connect the pieces together, and reviewing its work is easy because
I understand what the code is supposed to do.

The real risk is the opposite situation. If I don't understand what I want and prompt anyway, the result is a mess that is very hard to refactor.
I also noticed that AI will sometimes change things it wasn't supposed to touch, or read my words differently than I meant them. That is exactly why tests are such 
a good way to check that the AI's work stays on track.

The practices I found most important when working with an agent are tests and code reviews, but above all a clear, readable code structure.
DRY, YAGNI, good tests and understandable code matter, because if you give the agent too much freedom it starts to bloat the code with unnecessary parts.
I think the structure should be built together with a human who is actually in the process, and the agent fills in the gaps. The most useful things to learn were building 
MCP servers and doing test-driven development with the agent. Writing some tasks by hand and some with the agent was unexpectedly hard, but it showed me clearly where the agent fails.

In our miniproject we didn't really have rules for AI use. We just cared about keeping the code clean, and we could use AI as long as that held. 
I'd do the same at a workplace: the code has to stay clean and the tests relevant, not bloated. Our team noticed that AI pads unit 
and Robot tests with unnecessary things and tests easy cases while skipping the hard ones. So the rule I'd set is that we look closely at what 
the AI is testing and which design principles it's using, and we steer it toward the right structure.

AI didn't change how much we talked about code as a team. If anything it improved it. We mostly discussed the code and design decisions, 
and with AI we could quickly check each other's work and ask about things we didn't understand. It sped up how we prepared before talking and saved us a lot of time.
