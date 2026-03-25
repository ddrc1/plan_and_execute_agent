LS_DESCRIPTION: str = """
List all files in the virtual filesystem stored in agent state.
Shows what files currently exist in agent memory. Use this to orient yourself before other file operations and maintain awareness of your file organization.

No parameters required, simply call ls() to see all available files.
"""

READ_FILE_DESCRIPTION: str = """
Read content from a file in the virtual filesystem with optional pagination.
This tool returns file content with line numbers (like 'cat -n') and supports reading large files in chunks to avoid context overflow.

Parameters:
- file_path (required): Path to the file you want to read
- offset (optional, default=0): Line number to start reading from
- limit  (optional, default=2000): Maximum number of lines to read

Essential before making any edits to understand existing content. Always read a file before editing it.
"""

WRITE_FILE_DESCRIPTION: str = """
Create a new file or completely overwrite an existing file in the virtual filesystem.
This tool creates new files or replaces entire file contents. Use for initial file creation or complete rewrites. Files are stored persistently in agent state.

Parameters:
- file_path (required): Path where the file should be created/overwritten
- content (required): The complete content to write to the file

Important: This replaces the entire file content. Use edit_file for partial modifications.
"""