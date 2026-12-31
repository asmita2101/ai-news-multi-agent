🤖 Autonomous Multi-Agent AI News & Research Pipeline

An automated, serverless multi-agent AI system built with CrewAI and Google Gemini that hunts for the latest breakthroughs in Artificial Intelligence and academic papers from ArXiv, summarizes them into crisp Hinglish updates, and delivers them straight to Telegram every morning.

🏗️ System Architecture

Show Code
Download diagram SVG

✨ Key Features

• Autonomous Multi-Agent Collaboration: Uses CrewAI (Process.sequential) to coordinate specialized agents—a Research Hunter for data retrieval and a Tech Content Writer for synthesis.
• Custom Agentic Tools: Built custom @tool integrations for real-time news filtering (DDGS) and academic paper extraction (arXiv API).
• Zero-Cost Serverless Cloud Execution: Runs 24/7 on GitHub Actions via scheduled CRON jobs (30 2 * * * UTC / 8:00 AM IST), requiring zero local server maintenance.
• Secure Secret Management: API keys and tokens are encrypted and injected dynamically via GitHub Repository Secrets.
• Mobile-First Delivery: Pushes clean, link-verified summaries directly to Telegram using the Telegram Bot API.

🛠️ Tech Stack


Component	Technology
Agent Framework
	CrewAI (crewai[google-genai])
LLM Engine
	Google Gemini (gemini-3.5-flash-lite)
Search & Research Tools
	DuckDuckGo Search (ddgs), ArXiv API (arxiv)
Notification Delivery
	Telegram Bot API (requests)
Cloud Automation & CI/CD
	GitHub Actions
Language
	Python 3.11+

🛠️ Tech StackExport to Sheets

📁 Project Structure

Show Code
Download diagram SVG

🚀 Setup & Deployment Guide


1. Clone the Repository

bash
git clone https://github.com/asmita2101/ai-news-multi-agent.git
cd ai-news-multi-agent
Use code with caution.

2. Install Dependencies (Local Testing)

bash
pip install -r requirements.txt
Use code with caution.

3. Configure Environment Variables / GitHub Secrets

Add the following keys to your local environment or under Settings → Secrets and variables → Actions in GitHub:
• GEMINI_API_KEY: Your Google AI Studio API key.
• TELEGRAM_BOT_TOKEN: Token generated via @BotFather on Telegram.
• TELEGRAM_CHAT_ID: Your personal Telegram chat ID (retrieved via @userinfobot).

4. Run Manually or via Cloud

• Local Execution:bash
python news_agent.py
Use code with caution.
• Cloud Execution: Go to the Actions tab on GitHub → Select Daily AI News Multi-Agent → Click Run workflow.

🔮 Future Enhancements

• [ ] Add a Fact-Checker & Deduplication Agent with vector memory (ChromaDB) to prevent repeating previously sent articles.
• [ ] Upgrade workflow orchestration to LangGraph with cyclic reflection loops for deeper paper analysis.
• [ ] Support multi-user subscriptions via a lightweight FastAPI webhook.
