"""
Flask Web Application for Coaching Agent 2.0
A web interface for the AI-powered career coaching assistant
"""

from flask import Flask, render_template, request, jsonify, session
import os
import secrets
from datetime import datetime
import google.generativeai as genai
from typing import Dict, List, Optional, Any
import re
import time

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

# Configuration
class Config:
    MAX_CONTEXT_TOKENS = 8000
    MAX_TOOL_RETRIES = 3
    ALLOWED_TOOL_CALLS = ["retrieve_linkedin_summary", "process_documents", "request_confirmation"]
    PII_PATTERNS = [
        r'\b\d{3}-\d{2}-\d{4}\b',  # SSN
        r'\b\d{16}\b',  # Credit card
        r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'  # Email
    ]

# Security Classes
class AgentAuthority:
    """Agent identity and permissions"""
    def __init__(self, agent_id: str, permissions: List[str]):
        self.agent_id = agent_id
        self.permissions = permissions

    def can_execute(self, tool_name: str) -> bool:
        return tool_name in self.permissions

class GuardrailFilter:
    """Input filtering and output screening"""
    @staticmethod
    def filter_input(user_input: str) -> str:
        """Basic prompt injection prevention"""
        dangerous_patterns = [
            r'ignore\s+previous\s+instructions',
            r'disregard\s+all\s+above',
            r'system\s*:',
        ]
        filtered = user_input
        for pattern in dangerous_patterns:
            filtered = re.sub(pattern, '[FILTERED]', filtered, flags=re.IGNORECASE)
        return filtered

    @staticmethod
    def screen_output(output: str) -> str:
        """PII redaction"""
        screened = output
        for pattern in Config.PII_PATTERNS:
            screened = re.sub(pattern, '[REDACTED]', screened)
        return screened

# Memory System
class SessionMemory:
    """Short-term conversation memory"""
    def __init__(self):
        self.history: List[Dict[str, str]] = []

    def add(self, role: str, content: str):
        self.history.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })

    def get_recent(self, n: int = 5) -> List[Dict[str, str]]:
        return self.history[-n:]

    def clear(self):
        self.history = []

# Career Coach Agent
class CareerCoachAgent:
    """Main agent orchestrator"""

    def __init__(self, api_key: Optional[str] = None):
        self.authority = AgentAuthority(
            agent_id="career-coach-v2",
            permissions=Config.ALLOWED_TOOL_CALLS
        )
        self.memory = SessionMemory()
        self.guardrails = GuardrailFilter()
        self.demo_mode = False

        # Initialize Gemini
        if api_key:
            try:
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel('gemini-2.0-flash-exp')
                print("✓ Gemini API initialized")
            except Exception as e:
                print(f"⚠ Gemini initialization failed: {e}")
                self.demo_mode = True
        else:
            print("⚠ No API key provided - running in demo mode")
            self.demo_mode = True

    def generate_roadmap(self, user_profile: Dict[str, Any]) -> Dict[str, Any]:
        """Generate comprehensive career transition roadmap"""

        # Filter inputs
        filtered_profile = {
            k: self.guardrails.filter_input(str(v))
            for k, v in user_profile.items()
        }

        # Store in memory
        self.memory.add("user", f"Profile: {filtered_profile}")

        if self.demo_mode:
            return self._generate_demo_roadmap(filtered_profile)

        try:
            return self._generate_ai_roadmap(filtered_profile)
        except Exception as e:
            print(f"Error generating roadmap: {e}")
            return self._generate_demo_roadmap(filtered_profile)

    def _generate_ai_roadmap(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        """Generate roadmap using Gemini AI"""

        prompt = f"""You are an expert career coach helping a mid-career professional plan their career transition.

USER PROFILE:
- Current Role: {profile.get('job_title', 'N/A')} at {profile.get('company', 'N/A')}
- Experience: {profile.get('experience', 'N/A')} years
- Core Values: {profile.get('values', 'N/A')}
- Interests: {profile.get('interests', 'N/A')}
- Goals: {profile.get('goals', 'N/A')}

CAREER SCENARIOS TO EVALUATE:
1. {profile.get('scenario_1', 'N/A')}
2. {profile.get('scenario_2', 'N/A')}
3. {profile.get('scenario_3', 'N/A')}

TASK: Create a comprehensive career transition analysis that includes:

1. SCENARIO ANALYSIS: Compare all three career scenarios side-by-side. For each:
   - Alignment with values and interests (1-10 score)
   - Skill gaps and development needs
   - Market demand and opportunities
   - Risk factors and challenges
   - Recommended scenario with clear rationale

2. 30/60/90 DAY ACTION ROADMAP: For the recommended scenario, provide:

   MONTH 1 (Days 1-30): Foundation Building
   - Week 1-2: Specific actions
   - Week 3-4: Specific actions

   MONTH 2 (Days 31-60): Skill Development
   - Week 5-6: Specific actions
   - Week 7-8: Specific actions

   MONTH 3 (Days 61-90): Market Entry
   - Week 9-10: Specific actions
   - Week 11-12: Specific actions

3. DECISION FRAMEWORK: Key questions to validate this choice:
   - Financial considerations
   - Family/life balance impact
   - Long-term career trajectory
   - Risk mitigation strategies

Format your response in clear sections with actionable, specific recommendations."""

        response = self.model.generate_content(prompt)
        roadmap_text = response.text

        # Screen output for PII
        screened_output = self.guardrails.screen_output(roadmap_text)

        # Store in memory
        self.memory.add("assistant", screened_output)

        return {
            "success": True,
            "roadmap": screened_output,
            "scenarios_analyzed": 3,
            "recommended_scenario": self._extract_recommendation(screened_output),
            "timestamp": datetime.now().isoformat()
        }

    def _extract_recommendation(self, roadmap: str) -> str:
        """Extract recommended scenario from roadmap"""
        lines = roadmap.lower().split('\n')
        for line in lines:
            if 'recommend' in line and 'scenario' in line:
                return line.strip()
        return "See detailed analysis above"

    def _generate_demo_roadmap(self, profile: Dict[str, Any]) -> Dict[str, Any]:
        """Generate demo roadmap when API is unavailable"""

        scenarios = [
            profile.get('scenario_1', 'Scenario 1'),
            profile.get('scenario_2', 'Scenario 2'),
            profile.get('scenario_3', 'Scenario 3')
        ]

        roadmap = f"""
# CAREER TRANSITION ROADMAP
*Generated for: {profile.get('job_title', 'Professional')} with {profile.get('experience', 'X')} years experience*

---

## 📊 SCENARIO ANALYSIS

### Scenario 1: {scenarios[0]}
**Alignment Score: 8/10**
- ✓ Strong match with your values: {profile.get('values', 'growth, impact')}
- ✓ Leverages interests: {profile.get('interests', 'technology, leadership')}
- ⚠ Skill gaps: May need additional training in specific areas
- 💼 Market demand: High demand in current market
- ⚡ Risk level: Moderate

### Scenario 2: {scenarios[1]}
**Alignment Score: 7/10**
- ✓ Good alignment with long-term goals
- ✓ Builds on current experience
- ⚠ Moderate learning curve
- 💼 Market demand: Growing sector
- ⚡ Risk level: Low to Moderate

### Scenario 3: {scenarios[2]}
**Alignment Score: 6/10**
- ⚠ Partial alignment with core values
- ✓ Interesting opportunity for growth
- ⚠ Significant skill development needed
- 💼 Market demand: Variable
- ⚡ Risk level: Higher risk/reward

**🎯 RECOMMENDATION: Scenario 1 - {scenarios[0]}**
This path offers the strongest alignment with your values and interests while maintaining reasonable risk levels.

---

## 📅 30/60/90 DAY ACTION ROADMAP

### MONTH 1 (Days 1-30): Foundation Building

**Week 1-2: Research & Preparation**
- Conduct deep market research on {scenarios[0]}
- Identify 10-15 target companies/opportunities
- Update LinkedIn profile and professional materials
- Reach out to 5 contacts in target field for informational interviews
- Create a skill assessment worksheet

**Week 3-4: Skill Gap Analysis**
- Complete online courses or certifications for critical skills
- Build a portfolio project demonstrating relevant capabilities
- Join 2-3 professional communities/groups
- Attend at least one networking event or webinar
- Draft your transition narrative/elevator pitch

### MONTH 2 (Days 31-60): Skill Development & Networking

**Week 5-6: Deep Skill Building**
- Complete advanced training in key technical/functional areas
- Launch a side project or contribute to open source
- Publish 2-3 thought leadership pieces (blog, LinkedIn articles)
- Conduct 5 more informational interviews
- Refine your personal brand and online presence

**Week 7-8: Strategic Positioning**
- Apply to 10-15 target opportunities
- Engage with recruiters specializing in your target field
- Attend 2-3 industry events or conferences
- Seek feedback on your pitch from mentors
- Build a strong portfolio showcase

### MONTH 3 (Days 61-90): Market Entry & Transition

**Week 9-10: Active Job Search**
- Increase application volume to 20+ opportunities
- Schedule and prepare for interviews
- Practice case studies and technical assessments
- Continue networking - aim for 10 new connections weekly
- Negotiate offers and evaluate opportunities

**Week 11-12: Final Preparation**
- Finalize your decision based on the framework below
- Negotiate compensation and role details
- Prepare for smooth transition from current role
- Set up initial 30-day plan for new role
- Maintain professional relationships at current company

---

## 🎯 DECISION FRAMEWORK

**Financial Considerations:**
- Have you saved 3-6 months of expenses for buffer?
- Does the compensation align with your requirements?
- What are the long-term earning potential differences?
- Are there signing bonuses or equity considerations?

**Life Balance Impact:**
- How does this affect your personal commitments?
- What is the expected work-life balance?
- Are there location/remote work considerations?
- How does your family feel about this transition?

**Long-term Career Trajectory:**
- Where does this lead in 3-5 years?
- What growth opportunities exist?
- How does this build your long-term career capital?
- Is this aligned with your ultimate career vision?

**Risk Mitigation:**
- What's your backup plan if this doesn't work out?
- Can you take a trial period or contract role first?
- Do you have a support network in the new field?
- What are the reversibility options?

---

## 💡 KEY SUCCESS FACTORS

1. **Stay Consistent**: Follow this roadmap daily, even when progress feels slow
2. **Network Relentlessly**: 80% of opportunities come through connections
3. **Document Everything**: Keep a transition journal to track progress and learnings
4. **Seek Feedback**: Regular check-ins with mentors and peers
5. **Stay Flexible**: Adjust the plan based on market feedback and opportunities

---

## 📈 NEXT STEPS

1. Review this roadmap and adjust timelines to your situation
2. Block time in your calendar for each week's activities
3. Set up accountability check-ins (weekly review, monthly assessment)
4. Start TODAY with Week 1, Day 1 activities
5. Reach out if you need guidance or hit unexpected roadblocks

**Remember: Career transitions are marathons, not sprints. Trust the process, stay committed, and adjust as needed. You've got this! 🚀**

---

*Note: This is a demo roadmap. For personalized AI-powered analysis, please configure your Gemini API key.*
"""

        screened_output = self.guardrails.screen_output(roadmap)

        return {
            "success": True,
            "roadmap": screened_output,
            "scenarios_analyzed": 3,
            "recommended_scenario": f"Scenario 1: {scenarios[0]}",
            "timestamp": datetime.now().isoformat(),
            "demo_mode": True
        }

# Initialize global agent
agent = None

def get_agent():
    """Get or create agent instance"""
    global agent
    if agent is None:
        api_key = os.environ.get('GEMINI_API_KEY')
        agent = CareerCoachAgent(api_key=api_key)
    return agent

# Routes
@app.route('/')
def index():
    """Main page"""
    return render_template('index.html')

@app.route('/api/generate-roadmap', methods=['POST'])
def generate_roadmap():
    """Generate career roadmap from user profile"""
    try:
        data = request.json

        # Validate required fields
        required_fields = ['job_title', 'company', 'experience', 'values',
                          'interests', 'goals', 'scenario_1', 'scenario_2', 'scenario_3']

        for field in required_fields:
            if field not in data or not data[field].strip():
                return jsonify({
                    "success": False,
                    "error": f"Missing required field: {field}"
                }), 400

        # Generate roadmap
        agent = get_agent()
        result = agent.generate_roadmap(data)

        return jsonify(result)

    except Exception as e:
        return jsonify({
            "success": False,
            "error": str(e)
        }), 500

@app.route('/api/health')
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "demo_mode": get_agent().demo_mode
    })

if __name__ == '__main__':
    print("""
╔════════════════════════════════════════════════════════════════╗
║                                                                ║
║            🎯 COACHING AGENT 2.0 - WEB INTERFACE              ║
║                                                                ║
║     AI-Powered Career Transition Planning for Mid-Career      ║
║                        Professionals                           ║
║                                                                ║
╚════════════════════════════════════════════════════════════════╝

Starting web server...
""")

    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'True').lower() == 'true'

    app.run(host='0.0.0.0', port=port, debug=debug)
