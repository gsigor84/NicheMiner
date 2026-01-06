import os
import sys
from dotenv import load_dotenv
from crewai import Crew, Process
from agents import NicheMinerAgents
from tasks import NicheMinerTasks

# Setup environment
load_dotenv()

def run_niche_generator():
    print("=== NicheMiner: Master Sniper Menu ===")
    
    segments = {
        "1": "E-commerce Inventory Managers (The 'Supplier Bridge')",
        "2": "Construction Subcontractors (The 'Timesheet Bot')",
        "3": "Small Law Firms (The 'Docket Scraper')",
        "4": "Independent Logistics Brokers (The 'Load Board Auto-Filler')",
        "5": "Private Practice Therapists (The 'Superbill Generator')",
        "6": "Airbnb Property Managers (The 'Review Guard')",
        "7": "SaaS Sales Reps (The 'CRM Enriched')",
        "8": "Non-Profit Grant Writers (The 'Deadline Watchdog')",
        "9": "Freelance Video Editors (The 'Asset Sync')",
        "10": "Local Marketing Agencies (The 'GMB Post Scheduler')",
        "11": "Solar Sales Teams (The 'Commission Calculator')",
        "12": "Crypto Tax Accountants (The 'DeFi Normalizer')",
        "13": "Medical Billing Services (The 'Eligibility Checker')"
    }

    print("\nSelect a Target Segment to sniper-scout:")
    for key, val in segments.items():
        print(f"{key}. {val}")

    choice = input("\nEnter the number (1-13) of your choice: ").strip()
    
    # Validation & Selection
    selected_segment = segments.get(choice, segments["1"])
    print(f"\n🎯 Target Locked: {selected_segment}")

    # Initialize agents and tasks
    agents = NicheMinerAgents()
    tasks = NicheMinerTasks()
    
    # Define the Explorer Agent and Discovery Task with the target segment
    explorer = agents.explorer_agent()
    discovery = tasks.discovery_task(explorer, selected_segment)
    
    # Create the Scouting Crew
    scount_crew = Crew(
        agents=[explorer],
        tasks=[discovery],
        process=Process.sequential,
        verbose=True
    )
    
    # Execution
    print(f"\n[Phase 1] Scouting 10 Micro-Tool ideas for {selected_segment}...")
    niche_list_raw = scount_crew.kickoff()
    
    print("\n" + "="*40)
    print("TOP 10 MICRO-TOOL IDEAS FOUND")
    print("="*40)
    print(niche_list_raw)
    print("="*40)
    
    # Dynamic Filename generation
    clean_segment_name = selected_segment.split(' (')[0].lower().replace(' ', '_')
    output_file = f"niches_for_{clean_segment_name}.txt"
    
    print(f"\n💾 Saving list to '{output_file}'...")
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"=== 2026 HIGH GROWTH NICHES FOUND FOR: {selected_segment} ===\n\n")
            f.write(str(niche_list_raw))
        print(f"✅ Success! Ideas saved to {output_file}.")
        print("🚀 Task Complete. Exiting.")
        os._exit(0)
    except Exception as e:
        print(f"Error saving file: {e}")
        os._exit(1)

if __name__ == "__main__":
    if not os.getenv("OPENAI_API_KEY"):
        print("❌ Error: OPENAI_API_KEY not found in .env")
        sys.exit(1)
    
    run_niche_generator()
