class MockResponse:
    def __init__(self, content):
        self.content = content

class MockLLM:
    def __init__(self, model="mock"):
        self.model = model

    def invoke(self, prompt):
        # Return different responses based on the prompt content or just generic ones
        if "plan" in str(prompt).lower():
            return MockResponse("1. Research the topic\n2. Analyze findings\n3. Write report")
        elif "report" in str(prompt).lower() or "draft" in str(prompt).lower():
             return MockResponse("This is a mock draft report based on the research data. It covers the key points requested.")
        elif "critique" in str(prompt).lower():
             return MockResponse("No major issues. The draft looks good.")
        else:
            return MockResponse("Mock response")
