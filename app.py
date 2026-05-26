from flask import Flask, render_template, jsonify
import random
import time

app = Flask(__name__)

# Mock data for geopolitical events
GEOPOLITICAL_EVENTS = [
    {"id": 1, "title": "Global Chip Factory Setup in Vietnam", "type": "Economy", "impact": {"skills": {"AI/ML": 0.1, "Embedded Systems": 0.2, "Supply Chain Management": 0.15}, "jobs": {"Freelance Developer": 0.05, "Data Analyst": 0.03}}},
    {"id": 2, "title": "Major Tech Layoffs in US", "type": "Economy", "impact": {"skills": {"Cloud Computing": -0.1, "Cybersecurity": 0.05, "Project Management": -0.05}, "jobs": {"Freelance Developer": -0.15, "UI/UX Designer": -0.08}}},
    {"id": 3, "title": "Regional Trade Policy Shift (India-EU)", "type": "Politics", "impact": {"skills": {"International Business": 0.1, "Logistics": 0.08, "Data Privacy": 0.05}, "jobs": {"Content Writer": 0.07, "Legal Consultant": 0.04}}},
    {"id": 4, "title": "New AI Regulations in Europe", "type": "Regulation", "impact": {"skills": {"AI Ethics": 0.2, "Legal Tech": 0.1, "Data Science": 0.05}, "jobs": {"AI Consultant": 0.1, "Technical Writer": 0.03}}},
    {"id": 5, "title": "Investment in Green Energy in India", "type": "Economy", "impact": {"skills": {"Renewable Energy Tech": 0.25, "Environmental Engineering": 0.15, "Project Management": 0.05}, "jobs": {"Sustainability Consultant": 0.12, "Technical Writer": 0.04}}},
    {"id": 6, "title": "Global Semiconductor Shortage Eases", "type": "Economy", "impact": {"skills": {"Hardware Engineering": 0.1, "Embedded Systems": 0.08, "Supply Chain Management": -0.05}, "jobs": {"Manufacturing Engineer": 0.06, "Technical Support": 0.03}}},
    {"id": 7, "title": "Rise of Web3 Startups in Asia", "type": "Technology", "impact": {"skills": {"Blockchain Development": 0.2, "Smart Contract Auditing": 0.15, "Community Management": 0.1}, "jobs": {"Web3 Developer": 0.1, "Community Manager": 0.07}}},
    {"id": 8, "title": "Data Localization Laws in India", "type": "Regulation", "impact": {"skills": {"Data Privacy": 0.15, "Cybersecurity": 0.1, "Cloud Architecture": 0.05}, "jobs": {"Compliance Officer": 0.08, "Data Engineer": 0.06}}},
]

# Initial state of tech skills and freelance job volumes in India
tech_skills = {
    "AI/ML": 0.7,
    "Cloud Computing": 0.8,
    "Cybersecurity": 0.75,
    "Data Science": 0.65,
    "Web Development": 0.85,
    "Mobile Development": 0.7,
    "UI/UX Design": 0.6,
    "Blockchain Development": 0.4,
    "Embedded Systems": 0.5,
    "Supply Chain Management": 0.55,
    "Project Management": 0.7,
    "International Business": 0.45,
    "Logistics": 0.4,
    "Data Privacy": 0.5,
    "AI Ethics": 0.3,
    "Legal Tech": 0.35,
    "Renewable Energy Tech": 0.2,
    "Environmental Engineering": 0.15,
    "Hardware Engineering": 0.3,
    "Smart Contract Auditing": 0.25,
    "Community Management": 0.3,
}

freelance_jobs = {
    "Freelance Developer": 0.7,
    "Data Analyst": 0.6,
    "UI/UX Designer": 0.55,
    "Content Writer": 0.65,
    "Legal Consultant": 0.4,
    "AI Consultant": 0.3,
    "Technical Writer": 0.5,
    "Sustainability Consultant": 0.2,
    "Manufacturing Engineer": 0.35,
    "Technical Support": 0.45,
    "Web3 Developer": 0.25,
    "Community Manager": 0.2,
    "Compliance Officer": 0.3,
    "Data Engineer": 0.5,
}

# Function to simulate event impact
def apply_event_impact(event):
    global tech_skills, freelance_jobs
    for skill, change in event["impact"].get("skills", {}).items():
        tech_skills[skill] = round(max(0, min(1, tech_skills.get(skill, 0) + change)), 2)
    for job, change in event["impact"].get("jobs", {}).items():
        freelance_jobs[job] = round(max(0, min(1, freelance_jobs.get(job, 0) + change)), 2)

# Function to get a random event
def get_random_event():
    return random.choice(GEOPOLITICAL_EVENTS)

@app.route('/')
def index():
    # Simulate a new event each time the page loads
    event = get_random_event()
    apply_event_impact(event)
    
    # Sort skills and jobs for display
    sorted_skills = sorted(tech_skills.items(), key=lambda item: item[1], reverse=True)
    sorted_jobs = sorted(freelance_jobs.items(), key=lambda item: item[1], reverse=True)

    return render_template('index.html', event=event, skills=sorted_skills, jobs=sorted_jobs)

@app.route('/data')
def data():
    event = get_random_event()
    apply_event_impact(event)
    
    sorted_skills = sorted(tech_skills.items(), key=lambda item: item[1], reverse=True)
    sorted_jobs = sorted(freelance_jobs.items(), key=lambda item: item[1], reverse=True)
    
    return jsonify(event=event, skills=sorted_skills, jobs=sorted_jobs)

if __name__ == '__main__':
    app.run(debug=True)
