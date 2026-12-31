import os
from datetime import datetime
import arxiv
import requests
from ddgs import DDGS
from crewai import Agent, Task, Crew, Process, LLM
from crewai.tools import tool

# 1. Keys GitHub Secrets madhun surakshit gheu
GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")
TELEGRAM_BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
TELEGRAM_CHAT_ID = os.environ.get("TELEGRAM_CHAT_ID")

aajchi_tarikh = datetime.now().strftime("%d %B %Y")

gemini_llm = LLM(
    model="gemini/gemini-3.5-flash-lite",
    api_key=GEMINI_API_KEY
)

# ==========================================
# 2. RESEARCH AGENT SATHI TOOLS
# ==========================================

@tool("AI News Search Tool")
def search_ai_news(query: str) -> str:
    """Internet varun magil 7 divasanchya taza AI technology news shodhyasathi ha tool vapara."""
    try:
        results = DDGS().news(query, timelimit="w", max_results=6)
        if not results:
            results = DDGS().news(query, max_results=6)
        output = ""
        for r in results:
            output += f"Title: {r['title']}\nDate: {r.get('date', 'Recent')}\nSummary: {r['body']}\nURL: {r['url']}\n\n"
        return output if output else "No news found."
    except Exception as e:
        return f"Search error: {e}"

@tool("ArXiv Research Paper Tool")
def search_arxiv_papers(topic: str) -> str:
    """AI madhil sarvat navin (latest submitted) research papers (arXiv) shodhyasathi ha tool vapara."""
    try:
        client = arxiv.Client()
        search = arxiv.Search(
            query=topic,
            max_results=3,
            sort_by=arxiv.SortCriterion.SubmittedDate
        )
        output = ""
        for paper in client.results(search):
            pub_date = paper.published.strftime("%d %b %Y")
            output += f"Paper: {paper.title}\nPublished: {pub_date}\nAbstract: {paper.summary[:250]}...\nLink: {paper.entry_id}\n\n"
        return output
    except Exception as e:
        return f"ArXiv error: {e}"

# ==========================================
# 3. MULTI-AGENT TEAM (RESEARCHER + WRITER)
# ==========================================

research_agent = Agent(
    role="Senior AI News & Research Hunter",
    goal=f"Aajchi tarikh ({aajchi_tarikh}) lakshat gheun sarvat taza AI news ani navin ArXiv research papers shodhne.",
    backstory="Tu ek fast AI researcher ahes jo sarvat navin (recent dates chya) batmya ani papers shodhून aanto.",
    tools=[search_ai_news, search_arxiv_papers],
    llm=gemini_llm,
    max_iter=3,
    verbose=True
)

writer_agent = Agent(
    role="Hinglish Tech Content Writer",
    goal="Research Agent ne aanlelya mahiti madhun sarvat recent 3 AI news ani 2 research papers nivadun tyanchi soppya Hinglish madhe Telegram summary banavane.",
    backstory="Tu technical goshti soppya Hinglish bhashet samjavun sangnyat mahir ahes.",
    llm=gemini_llm,
    max_iter=2,
    verbose=True
)

# ==========================================
# 4. TASKS
# ==========================================

task_research = Task(
    description=f"Aaj ({aajchi_tarikh}) chya aspaschya taza 'artificial intelligence AI breakthroughs' baddal 4-5 news articles ani 2-3 sarvat navin ArXiv research papers shodh.",
    expected_output="Recent news titles, dates, details, research paper names ani links chi yadi.",
    agent=research_agent
)

task_write = Task(
    description=(
        f"Aaj ({aajchi_tarikh}) chya mahiti varun ek mast Telegram update banav. "
        "Sarvat recent dates aslelya 3 AI news ani 2 research papers chi soppya Hinglish madhe 2 olinchi summary lihi. "
        "Pratyek point khali tarikh (Date) ani original link nakki tak. Emojis vapar."
    ),
    expected_output="Telegram var pathavnyasathi tayar aslela clean Hinglish message.",
    agent=writer_agent
)

# ==========================================
# 5. CREW RUN KARUN MULTI-USER BROADCAST KARUYA
# ==========================================

ai_news_crew = Crew(
    agents=[research_agent, writer_agent],
    tasks=[task_research, task_write],
    process=Process.sequential,
    verbose=True
)

print(f"🚀 {aajchi_tarikh} chya taza updates sathi Multi-Agent Crew kamala lagli ahe...")
result = ai_news_crew.kickoff()

final_message = str(result)

# Comma ne vegle kelele saglyanche Chat IDs gheu (Multi-User Support)
chat_ids = str(TELEGRAM_CHAT_ID).split(",")
telegram_url = "https://" + "api.telegram.org" + "/bot" + str(TELEGRAM_BOT_TOKEN) + "/sendMessage"

for cid in chat_ids:
    clean_id = cid.strip()
    if clean_id:
        payload = {
            "chat_id": clean_id,
            "text": final_message[:4000],
            "disable_web_page_preview": True
        }
        res = requests.post(telegram_url, json=payload)
        if res.status_code == 200:
            print(f"✅ Yashasvi! Message pathavla gela: {clean_id}")
        else:
            print(f"❌ Error ({clean_id}): {res.text}")
