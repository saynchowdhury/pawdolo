"""
Pawdolo Agent Team Integration
Automatically loads and activates agents based on prompts
"""

from typing import List, Dict, Optional
from pathlib import Path
import re


class AgentTeam:
    """
    Pawdolo Development Team - Auto-activating agents
    
    This class automatically loads and activates relevant agents
    based on the context of user prompts.
    """
    
    AGENT_TRIGGERS = {
        "product-manager": [
            "requirements", "user stories", "planning", "features", 
            "roadmap", "prioritize", "sprint", "backlog", "mvp",
            "stakeholder", "persona", "acceptance criteria"
        ],
        "technical-architect": [
            "architecture", "design", "tech stack", "api design", 
            "system", "scalability", "microservices", "pattern",
            "component", "integration", "infrastructure"
        ],
        "backend-lead": [
            "api", "backend", "database", "endpoint", "fastapi", 
            "python", "yt-dlp", "download", "model", "service",
            "repository", "authentication", "jwt", "sql", "query"
        ],
        "frontend-lead": [
            "ui", "frontend", "react", "component", "electron", 
            "typescript", "interface", "jsx", "tsx", "state",
            "hooks", "props", "render", "dom"
        ],
        "devops-engineer": [
            "deploy", "docker", "ci/cd", "pipeline", "infrastructure", 
            "kubernetes", "cloud", "aws", "azure", "gcp",
            "container", "orchestration", "monitoring", "logging"
        ],
        "qa-lead": [
            "test", "qa", "quality", "pytest", "playwright", 
            "automation", "bug", "coverage", "assertion",
            "mock", "fixture", "e2e", "integration"
        ],
        "security-engineer": [
            "security", "vulnerability", "audit", "encryption", 
            "owasp", "compliance", "gdpr", "auth", "xss",
            "csrf", "injection", "rate limit", "cors"
        ],
        "ui-ux-designer": [
            "design", "ui", "ux", "wireframe", "prototype", 
            "accessibility", "figma", "mockup", "theme",
            "color", "typography", "layout", "responsive"
        ],
        "data-engineer": [
            "data", "database", "cache", "redis", "analytics", 
            "pipeline", "etl", "schema", "migration", "index",
            "optimization", "warehouse", "etl"
        ],
        "scrum-master": [
            "sprint", "standup", "blocker", "retrospective", 
            "agile", "velocity", "ceremony", "planning",
            "review", "demo", "backlog refinement"
        ]
    }
    
    def __init__(self, skills_path: str = None):
        self.skills_path = Path(skills_path) if skills_path else Path(".pi/skills")
        self.active_agents: List[str] = []
        self.agent_skills: Dict[str, str] = {}
        self._load_skills()
    
    def _load_skills(self):
        """Load all agent skill files"""
        for agent_name in self.AGENT_TRIGGERS.keys():
            skill_file = self.skills_path / agent_name / "SKILL.md"
            if skill_file.exists():
                with open(skill_file, 'r', encoding='utf-8') as f:
                    self.agent_skills[agent_name] = f.read()
    
    def activate(self, prompt: str) -> List[str]:
        """
        Activate relevant agents based on prompt keywords
        
        Args:
            prompt: User prompt or task description
            
        Returns:
            List of activated agent names
        """
        self.active_agents = []
        prompt_lower = prompt.lower()
        
        for agent_name, triggers in self.AGENT_TRIGGERS.items():
            for trigger in triggers:
                if trigger.lower() in prompt_lower:
                    self.active_agents.append(agent_name)
                    break
        
        # Default to scrum-master if no agents activated
        if not self.active_agents:
            self.active_agents = ["scrum-master"]
        
        return self.active_agents
    
    def get_skill_content(self, agent_name: str) -> Optional[str]:
        """Get skill content for a specific agent"""
        return self.agent_skills.get(agent_name)
    
    def get_active_skills(self) -> Dict[str, str]:
        """Get skill content for all active agents"""
        return {
            name: self.agent_skills[name] 
            for name in self.active_agents 
            if name in self.agent_skills
        }
    
    def generate_team_response(self, prompt: str) -> str:
        """
        Generate a response showing which agents are activated
        
        Args:
            prompt: User prompt
            
        Returns:
            Formatted response with active agents
        """
        agents = self.activate(prompt)
        
        response = f"🚀 **Pawdolo Team: Activating {len(agents)} agent(s)**\n\n"
        
        agent_roles = {
            "product-manager": "📋 Product Manager",
            "technical-architect": "🏗️ Technical Architect",
            "backend-lead": "⚙️ Backend Lead",
            "frontend-lead": "🎨 Frontend Lead",
            "devops-engineer": "🔧 DevOps Engineer",
            "qa-lead": "🧪 QA Lead",
            "security-engineer": "🔒 Security Engineer",
            "ui-ux-designer": "✏️ UI/UX Designer",
            "data-engineer": "📊 Data Engineer",
            "scrum-master": "📅 Scrum Master"
        }
        
        for agent in agents:
            role = agent_roles.get(agent, agent)
            response += f"✅ {role} (`/skill:{agent}`)\n"
        
        response += "\n💡 Use `/skill:<agent-name>` to load full skill details\n"
        
        return response
    
    def list_all_agents(self) -> str:
        """List all available agents with their triggers"""
        response = "👥 **Pawdolo Development Team**\n\n"
        response += "=" * 50 + "\n\n"
        
        agent_info = {
            "product-manager": ("📋", "Requirements & Planning"),
            "technical-architect": ("🏗️", "System Architecture"),
            "backend-lead": ("⚙️", "Backend Development"),
            "frontend-lead": ("🎨", "Frontend Development"),
            "devops-engineer": ("🔧", "DevOps & Deployment"),
            "qa-lead": ("🧪", "Quality Assurance"),
            "security-engineer": ("🔒", "Security Engineering"),
            "ui-ux-designer": ("✏️", "UI/UX Design"),
            "data-engineer": ("📊", "Data Engineering"),
            "scrum-master": ("📅", "Agile Coordination")
        }
        
        for i, (agent, (icon, specialty)) in enumerate(agent_info.items(), 1):
            status = "🟢" if agent in self.active_agents else "⚪"
            response += f"{i}. {status} {icon} **{agent}**\n"
            response += f"   Specialty: {specialty}\n"
            response += f"   Command: `/skill:{agent}`\n"
            response += f"   Triggers: {', '.join(self.AGENT_TRIGGERS[agent][:4])}...\n\n"
        
        return response


# Global team instance
team = AgentTeam()


def activate_agents(prompt: str) -> List[str]:
    """Convenience function to activate agents"""
    return team.activate(prompt)


def get_team_response(prompt: str) -> str:
    """Convenience function to get team response"""
    return team.generate_team_response(prompt)


def list_agents() -> str:
    """Convenience function to list agents"""
    return team.list_all_agents()
