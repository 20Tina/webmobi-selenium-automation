# Webmobi Selenium Automation – QA Validation (Cursor AI Assignment)

This project automates login and event creation on events.webmobi.com using  
Selenium + Python with test execution running in GitHub Actions CI.  
The assignment was completed inside Cursor AI, using its VS Code–like environment for code generation and execution.

---

## Project Overview

The automation performs the following:

1.Login Automation
   - Loads credentials from `.env`  
   - Logs into events.webmobi.com  
   - Asserts successful login

2. Event Creation Automation 
   - Creates a new event dynamically  
   - Validates that the event appears in the events list

3. Assertions / Validations
   - Ensures login succeeded  
   - Ensures event creation succeeded

4. CI Pipeline
   - GitHub Action installs dependencies  
   - Runs Selenium tests in headless mode  
   - Uploads screenshots/logs as artifacts

5. Cursor AI Agent Usage 
   - Code generated and debugged using Cursor’s built-in AI  
   - Prompt used is included in `cursor_agent_prompt.txt`




