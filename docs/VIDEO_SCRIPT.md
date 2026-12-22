## Why Carvana? Why now?

"What makes Carvana interesting to me is that it's not just an online platform for buying cars. Behind every purchase, there's a complex system connecting inventory, financing, payments, logistics, and delivery. As someone who enjoys building backend systems and solving engineering problems, that's the kind of complexity I want to work on.

What makes this an exciting time to join is Carvana's growth. The company recently reported a 39% increase in vehicles sold year over year, which means its technology needs to keep scaling efficiently.

I'm also interested in how Carvana is incorporating AI to improve customer experiences and automate operations.

And the Apex program makes this opportunity even more appealing because I can learn from experienced engineers while contributing to real products that customers depend on."

## Why Software Engineering?

"Software Engineering fits the way I think. I like decomposing ambiguous problems into clear components and building systems that are testable and useful. In my master's work, I built a Go-based microservices system with Kafka, PostgreSQL, Redis and gRPC, plus observability through Prometheus and Grafana. I also built MeetAI, a full-stack video application with real-time AI agents and transcripts. Those projects taught me to care about reliability, architecture and the user experience—not just getting code to run."

## The Build: AutoMatch Lab

**Show `docs/DESIGN_DECISIONS.md` > Problem and Alternatives**

"For the project I want to walk through, I worked on AutoMatch Lab—an AI-assisted vehicle decision prototype. The problem was that people don't just want a list of cars. They want help understanding trade-offs between price, fuel economy, space and monthly payment. I considered a pure chatbot first, but that risks inventing vehicle details or doing unreliable financial math."

**Show `prompts/agent_system.txt` and `prompts/02_scaffold.md`**

"My key choice was a hybrid design: AI interprets what the buyer values, while ordinary code handles facts and calculations. I used AI as a coding collaborator to explore that architecture and scaffold pieces of the API. I refined the instructions to require tool calls, keep recommendations grounded in our sample inventory, and state that a monthly payment is only an estimate. This prompt is part of the real application—not just a slide."

** `engine.py` > `monthly_payment` and `search_inventory`; then `agent.py` > tool dispatch**

"Here, the search function enforces the buyer's max budget and MPG, and the payment function calculates amortization deterministically. I didn't want a model guessing a monthly figure. In the agent loop, the model can request searches, payment estimates, and comparisons, but the backend validates vehicle IDs and applies the hard filters itself. That's the boundary I care about: let the model communicate and reason, but don't outsource correctness."

**Show `tests/test_engine.py` and `evidence/test_results.txt`**

"I tested edge cases rather than only the happy path—zero interest, over-budget inventory, empty results, invalid IDs and API validation. For example, if the price cap is $25,000, the service must never recommend a $28,000 car, regardless of what the model asks for. Tests helped turn an AI-assisted prototype into something more dependable."

**Show Browser > Behind the build > trace**

"This screen shows the tool boundary. With the model enabled, I can inspect the actual tool calls and their outputs. If the API is unavailable, the app explicitly switches to a rules-only preview, so I don't present heuristic output as AI. The biggest lesson for me was that building with AI is as much about verification and responsible architecture as it is about speed."

##Close

"That's the kind of Software Engineering I want to do at Carvana: fast experimentation, clear thinking about trade-offs, and systems that customers can trust."
