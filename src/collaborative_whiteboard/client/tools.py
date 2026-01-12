# Tool handlers for extensibility
# Currently integrated in canvas.py, but can be expanded here

class ToolManager:
    def __init__(self, canvas):
        self.canvas = canvas

    def select_tool(self, tool: str):
        self.canvas.set_tool(tool)
