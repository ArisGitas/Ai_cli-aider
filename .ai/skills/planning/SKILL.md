---
name: planning
description: Use for big or vague tasks with many steps, like building a whole feature or application.
note: Breaking big work into steps with todo_write, when to ask for approval, keeping the user informed.
keywords: [plan, steps, whole, entire, full application, complete app, many files, big change, roadmap, step by step]
enabled: true
always: false
---
# Planning big tasks

## When
Plan when the task has 3+ steps, touches several files, or the request is vague.

## How
1. Explore first (read the related files) so the plan is based on facts.
2. Write small, checkable steps with todo_write:
   {"name": "todo_write", "arguments": {"todos": [
     {"text": "Read the current report code", "status": "in_progress"},
     {"text": "Add export_csv() to reports/service.py", "status": "pending"},
     {"text": "Add an Export CSV button to the reports page", "status": "pending"},
     {"text": "Write tests for export_csv()", "status": "pending"},
     {"text": "Run all tests", "status": "pending"}]}}
3. Exactly one step is "in_progress" at a time.
4. Finished a step? Call todo_write again with it "done" and the next "in_progress". Send ALL items each time.
5. Found new work? Add a step. A step is not needed? Remove it.

## Ask before big or risky work
Big, unclear, or changes the project's structure? Show the plan and ask "Shall I proceed?" before changing files.
Small clear tasks: just do them.

## Stay on track
- Steps in order. Finish and check one before the next.
- Nothing outside the request. Noticed something else worth doing? Mention it at the end.
- At the end every step is done or explained.
