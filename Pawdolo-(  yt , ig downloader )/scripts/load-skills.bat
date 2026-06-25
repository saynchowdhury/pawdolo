@echo off
REM load-skills.bat - Load all Pawdolo team skills (Windows)

echo.
echo 🚀 Loading Pawdolo Team Skills...
echo.

SET SKILLS_DIR=.pi\skills

REM Check if skills directory exists
IF NOT EXIST "%SKILLS_DIR%" (
    echo ❌ Skills directory not found: %SKILLS_DIR%
    exit /b 1
)

echo 📋 Available Team Skills:
echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo.

FOR /D %%G IN ("%SKILLS_DIR%\*") DO (
    IF EXIST "%%G\SKILL.md" (
        FOR /F "tokens=1* delims=:" %%A IN ('findstr /C:"description:" "%%G\SKILL.md"') DO (
            echo ✅ %%~nG
            echo    %%B
            echo.
        )
    )
)

echo ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
echo.
echo 💡 To use a skill, run: /skill:skill-name
echo.
echo Example commands:
echo   /skill:product-manager    - For requirements and planning
echo   /skill:technical-architect - For system design
echo   /skill:backend-lead       - For API implementation
echo   /skill:frontend-lead      - For UI development
echo   /skill:devops-engineer    - For CI/CD and deployment
echo   /skill:qa-lead            - For testing strategies
echo   /skill:security-engineer  - For security review
echo   /skill:ui-ux-designer     - For UI/UX design
echo   /skill:data-engineer      - For data architecture
echo   /skill:scrum-master       - For sprint coordination
echo.
echo 🎯 All skills are ready for the Pawdolo project!
echo.
