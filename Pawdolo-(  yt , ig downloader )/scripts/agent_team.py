#!/usr/bin/env python3
"""
Pawdolo Agent Team Manager
Automatically loads and activates agents based on user prompts
"""

import os
import json
import re
from pathlib import Path
from typing import List, Dict, Optional
from dataclasses import dataclass


@dataclass
class Agent:
    id: str
    name: str
    role: str
    skill: str
    triggers: List[str]
    status: str = "idle"
    skill_content: Optional[str] = None


class AgentTeamManager:
    """Manages the Pawdolo development team of 10 agents"""
    
    def __init__(self, project_root: str = None):
        self.project_root = Path(project_root) if project_root else Path.cwd()
        self.agents: List[Agent] = []
        self.skills_path = self.project_root / ".pi" / "skills"
        self.config_path = self.project_root / ".agents.json"
        self.load_agents()
    
    def load_agents(self):
        """Load agent configuration and skills"""
        if not self.config_path.exists():
            print(f"⚠️  Config not found: {self.config_path}")
            return
        
        with open(self.config_path, 'r') as f:
            config = json.load(f)
        
        for agent_config in config.get('agents', []):
            agent = Agent(
                id=agent_config['id'],
                name=agent_config['name'],
                role=agent_config['role'],
                skill=agent_config['skill'],
                triggers=agent_config.get('triggers', []),
                status=agent_config.get('status', 'idle')
            )
            
            # Load skill content
            skill_file = self.skills_path / agent.name / "SKILL.md"
            if skill_file.exists():
                with open(skill_file, 'r') as f:
                    agent.skill_content = f.read()
            
            self.agents.append(agent)
        
        print(f"✅ Loaded {len(self.agents)} agents")
    
    def find_relevant_agents(self, prompt: str) -> List[Agent]:
        """Find agents relevant to the prompt based on trigger keywords"""
        prompt_lower = prompt.lower()
        relevant = []
        
        for agent in self.agents:
            for trigger in agent.triggers:
                if trigger.lower() in prompt_lower:
                    relevant.append(agent)
                    agent.status = "active"
                    break
        
        # If no agents found, default to scrum-master for coordination
        if not relevant:
            scrum_master = next((a for a in self.agents if a.name == "scrum-master"), None)
            if scrum_master:
                relevant.append(scrum_master)
        
        return relevant
    
    def activate_agents(self, prompt: str) -> str:
        """Activate relevant agents and return their skill content"""
        relevant_agents = self.find_relevant_agents(prompt)
        
        if not relevant_agents:
            return "No relevant agents found for this prompt."
        
        response = f"🚀 Activating {len(relevant_agents)} agent(s) for your request:\n\n"
        
        for agent in relevant_agents:
            response += f"## 👤 {agent.role} (@{agent.name})\n\n"
            response += f"**Status:** {agent.status}\n\n"
            
            if agent.skill_content:
                # Extract key sections from skill
                if "## Workflows" in agent.skill_content:
                    workflows = agent.skill_content.split("## Workflows")[1].split("##")[0]
                    response += f"### Workflows\n{workflows}\n"
            
            response += "\n---\n\n"
        
        return response
    
    def list_agents(self) -> str:
        """List all available agents"""
        response = "👥 Pawdolo Development Team\n\n"
        response += "=" * 50 + "\n\n"
        
        for i, agent in enumerate(self.agents, 1):
            status_icon = "🟢" if agent.status == "active" else "⚪"
            response += f"{i}. {status_icon} **{agent.role}**\n"
            response += f"   - ID: `{agent.name}`\n"
            response += f"   - Skill: `/skill:{agent.name}`\n"
            response += f"   - Triggers: {', '.join(agent.triggers[:5])}...\n\n"
        
        return response
    
    def get_agent(self, name: str) -> Optional[Agent]:
        """Get a specific agent by name"""
        for agent in self.agents:
            if agent.name == name:
                return agent
        return None


def main():
    """CLI interface for agent team manager"""
    import sys
    
    manager = AgentTeamManager()
    
    if len(sys.argv) < 2:
        print(manager.list_agents())
        return
    
    command = sys.argv[1]
    
    if command == "list":
        print(manager.list_agents())
    
    elif command == "activate" and len(sys.argv) > 2:
        prompt = " ".join(sys.argv[2:])
        print(manager.activate_agents(prompt))
    
    elif command == "agent" and len(sys.argv) > 2:
        agent = manager.get_agent(sys.argv[2])
        if agent:
            print(f"Agent: {agent.role} (@{agent.name})")
            print(f"Status: {agent.status}")
            print(f"Triggers: {agent.triggers}")
        else:
            print(f"Agent '{sys.argv[2]}' not found")
    
    else:
        print("Usage:")
        print("  python agent_team.py list")
        print("  python agent_team.py activate <prompt>")
        print("  python agent_team.py agent <name>")


if __name__ == "__main__":
    main()
