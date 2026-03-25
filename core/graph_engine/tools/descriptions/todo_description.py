UPDATE_TODOS_DESCRIPTION: str = """
Manage structured tasks lists for tracking progress through complex workflows

## Progress Updates
- Call write_todos to change tasks status or edit content
- Reflect real-time progress; don't batch completions
- If blocked, keep in_progress and add new task describing blocker

## Best Practices
- Only one in_progress task at a time
- Mark completed immediately when task is fully done
- Always send the full updated list when making changes

## Parameters
- todos: List of steps with content and status fields

## Returns
Updates the todo list
"""