"""
Pawdolo Agent Team - Middleware
Automatically activates relevant agents based on API request context
"""

from fastapi import Request
from typing import Callable
import re
from pathlib import Path


class AgentTeamMiddleware:
    """Middleware that activates agents based on request context"""
    
    def __init__(self, app):
        self.app = app
        self.agents = self._load_agents()
    
    def _load_agents(self) -> dict:
        """Load agent configurations"""
        agents = {}
        skills_path = Path(".pi/skills")
        
        if not skills_path.exists():
            return agents
        
        agent_names = [
            "product-manager",
            "technical-architect",
            "backend-lead",
            "frontend-lead",
            "devops-engineer",
            "qa-lead",
            "security-engineer",
            "ui-ux-designer",
            "data-engineer",
            "scrum-master"
        ]
        
        for name in agent_names:
            skill_file = skills_path / name / "SKILL.md"
            if skill_file.exists():
                with open(skill_file, 'r') as f:
                    content = f.read()
                    # Extract triggers from skill description
                    agents[name] = {
                        "name": name,
                        "content": content,
                        "active": False
                    }
        
        return agents
    
    def _find_relevant_agents(self, text: str) -> list:
        """Find agents relevant to the text"""
        text_lower = text.lower()
        relevant = []
        
        trigger_map = {
            "product-manager": ["requirements", "user stories", "planning", "features", "roadmap", "prioritize", "sprint", "backlog"],
            "technical-architect": ["architecture", "design", "tech stack", "api design", "system", "scalability"],
            "backend-lead": ["api", "backend", "database", "endpoint", "fastapi", "python", "yt-dlp", "download"],
            "frontend-lead": ["ui", "frontend", "react", "component", "electron", "typescript", "interface"],
            "devops-engineer": ["deploy", "docker", "ci/cd", "pipeline", "infrastructure", "kubernetes"],
            "qa-lead": ["test", "qa", "quality", "pytest", "playwright", "automation", "bug"],
            "security-engineer": ["security", "vulnerability", "audit", "encryption", "owasp"],
            "ui-ux-designer": ["design", "ui", "ux", "wireframe", "prototype", "accessibility"],
            "data-engineer": ["data", "database", "cache", "redis", "analytics", "pipeline"],
            "scrum-master": ["sprint", "standup", "blocker", "retrospective", "agile", "velocity"]
        }
        
        for agent_name, triggers in trigger_map.items():
            for trigger in triggers:
                if trigger in text_lower:
                    relevant.append(agent_name)
                    break
        
        return relevant
    
    async def __call__(self, scope, receive, send):
        """Process request and activate relevant agents"""
        if scope["type"] == "http":
            # Check request path for agent activation clues
            path = scope.get("path", "")
            
            # Activate backend-lead for download endpoints
            if "/download" in path:
                self.agents.get("backend-lead", {}).setdefault("active", True)
            
            # Activate frontend-lead for UI-related paths
            if "/api/v1/settings" in path:
                self.agents.get("frontend-lead", {}).setdefault("active", True)
        
        return await self.app(scope, receive, send)


def activate_agents_for_task(task_description: str) -> list:
    """
    Activate relevant agents for a given task
    
    Usage:
        agents = activate_agents_for_task("Create a new download endpoint")
        for agent in agents:
            print(f"Activating: {agent}")
    """
    trigger_map = {
        "product-manager": ["requirements", "user stories", "planning", "features", "roadmap", "prioritize", "sprint", "backlog"],
        "technical-architect": ["architecture", "design", "tech stack", "api design", "system", "scalability"],
        "backend-lead": ["api", "backend", "database", "endpoint", "fastapi", "python", "yt-dlp", "download"],
        "frontend-lead": ["ui", "frontend", "react", "component", "electron", "typescript", "interface"],
        "devops-engineer": ["deploy", "docker", "ci/cd", "pipeline", "infrastructure", "kubernetes"],
        "qa-lead": ["test", "qa", "quality", "pytest", "playwright", "automation", "bug"],
        "security-engineer": ["security", "vulnerability", "audit", "encryption", "owasp"],
        "ui-ux-designer": ["design", "ui", "ux", "wireframe", "prototype", "accessibility"],
        "data-engineer": ["data", "database", "cache", "redis", "analytics", "pipeline"],
        "scrum-master": ["sprint", "standup", "blocker", "retrospective", "agile", "velocity"]
    }
    
    text_lower = task_description.lower()
    relevant = []
    
    for agent_name, triggers in trigger_map.items():
        for trigger in triggers:
            if trigger in text_lower:
                relevant.append(agent_name)
                break
    
    return relevant
