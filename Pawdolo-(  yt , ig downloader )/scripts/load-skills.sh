#!/bin/bash
# load-skills.sh - Load all Pawdolo team skills

echo "🚀 Loading Pawdolo Team Skills..."
echo ""

SKILLS_DIR=".pi/skills"

# Check if skills directory exists
if [ ! -d "$SKILLS_DIR" ]; then
    echo "❌ Skills directory not found: $SKILLS_DIR"
    exit 1
fi

# List all available skills
echo "📋 Available Team Skills:"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

for skill_dir in "$SKILLS_DIR"/*/; do
    if [ -d "$skill_dir" ]; then
        skill_name=$(basename "$skill_dir")
        skill_file="$skill_dir/SKILL.md"
        
        if [ -f "$skill_file" ]; then
            # Extract description from frontmatter
            description=$(grep -A1 "^description:" "$skill_file" | tail -1 | sed 's/^description: //')
            echo "✅ $skill_name"
            echo "   $description"
            echo ""
        fi
    fi
done

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "💡 To use a skill, run: /skill:<skill-name>"
echo ""
echo "Example commands:"
echo "  /skill:product-manager    - For requirements and planning"
echo "  /skill:technical-architect - For system design"
echo "  /skill:backend-lead       - For API implementation"
echo "  /skill:frontend-lead      - For UI development"
echo "  /skill:devops-engineer    - For CI/CD and deployment"
echo "  /skill:qa-lead            - For testing strategies"
echo "  /skill:security-engineer  - For security review"
echo "  /skill:ui-ux-designer     - For UI/UX design"
echo "  /skill:data-engineer      - For data architecture"
echo "  /skill:scrum-master       - For sprint coordination"
echo ""
echo "🎯 All skills are ready for the Pawdolo project!"
