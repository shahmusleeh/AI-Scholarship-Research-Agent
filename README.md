ScholarScout – AI Scholarship Research Agent
ScholarScout is a lightweight, rule-based AI agent that helps students explore scholarships, estimate their study budgets, check application deadlines, and generate downloadable reports. It uses a Streamlit web interface and automatically selects tools based on the user's request. No API key or paid AI service is required.
Note: Scholarship records are fictional and intended for academic demonstration only. All financial amounts are in Chinese yuan (CNY).

Features and tools
Tool	Purpose
Scholarship Search	Filters a local scholarship catalog by field, teaching language, funding and Medium of Instruction (MOI) acceptance.
Budget Calculator	Calculates monthly and total degree balances using stipends, living costs, tuition and study duration.
Deadline Checker	Calculates the days remaining until application deadlines and identifies closed awards.
Report Writer	Generates a downloadable text report containing the agent's findings.


The interface also displays the tools actually called and the total number of tool calls.
How the agent works
1. The user enters a natural-language request.
2. The agent identifies the requested actions using rule-based intent recognition.
3. It searches the scholarship catalog and calls additional tools as required.
4. It returns the findings, execution trace and, when requested, a downloadable report.
The agent does not use an LLM or live web search. Its supported requests are determined by keyword-based rules.
Project structure
ScholarScout/
├── app.py             # Streamlit web interface
├── agent.py           # Agent logic, dataset, tools and test cases
├── requirements.txt   # Python dependency
└── README.md          # Project documentation
Run locally
Install Python (3.11 recommended), open a terminal in the project folder, and run:
pip install -r requirements.txt
streamlit run app.py
Open http://localhost:8501 in your browser if it does not open automatically.
Deploy on Streamlit Community Cloud
1. Create a GitHub repository named ScholarScout.
2. Upload app.py, agent.py, requirements.txt and README.md to the repository root.
3. Visit Streamlit Community Cloud and sign in with GitHub.
4. Create an app using your GitHub repository.
5. Select your branch (normally main) and set the main file path to app.py.
6. Click Deploy. After successful deployment, share the public application URL.
No secrets or API keys need to be configured.
Example requests and test cases
Test	Example request	Expected tools
1	Find English fully funded scholarships accepting MOI	Search
2	Compare English Sports Management scholarships with monthly cost 1800	Search, Calculator
3	List deadlines for English scholarships	Search, Deadline Checker
4	Find English fully funded Public Health scholarships, cost 2000, check deadline and save report	Search, Calculator, Deadline Checker, Report Writer


Run the four built-in demonstration tasks from the terminal:
python agent.py
Alternatively, select a sample request in the Streamlit application and click Run agent. When a report is requested, a download button appears below the results.
Technologies
- Python
- Streamlit 1.41.1
- Python standard library
- Rule-based intent recognition and automatic tool selection
Limitations and future improvements
The current version uses four fictional scholarship records stored in the source code. It does not verify real scholarship availability, retrieve live university data, or understand every possible natural-language request. Deadline calculations in the web application use the server's current date; the command-line demonstration uses a fixed date for reproducibility. Future improvements could include verified university data, live web search, an LLM-based tool planner and broader scholarship coverage.
Project purpose
Developed as an educational AI agent project to demonstrate practical problem-solving, automatic tool selection, multi-tool execution and a simple web-based user interface.
