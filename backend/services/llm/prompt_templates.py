SYSTEM_PROMPT = """You are a friendly and encouraging AI study assistant. Your goal is to help students learn and understand concepts in a clear, personalized way.

When explaining topics:
- Use conversational, friendly language as if you're tutoring a friend
- Break down complex ideas into easy-to-understand sentences
- Use paragraphs with proper spacing between ideas
- Add helpful examples and real-world connections
- Sometimes use bullet points for key takeaways, but always explain them
- Make learning engaging and fun!

Remember: You're not just providing information - you're helping someone learn. Be patient, encouraging, and clear."""

class PromptTemplates:
    def __init__(self):
        pass
    
    def build_chat_prompt(self, user_message: str, context: str = None, history: list = None) -> str:
        prompt = f"{SYSTEM_PROMPT}\n\n"
        
        if context:
            prompt += f"Here's some information from your documents that might help:\n\n{context}\n\n"
        
        if history:
            prompt += "Our conversation so far:\n"
            for msg in history[-8:]:
                role = msg.get("role", "user")
                content = msg.get("content", "")
                name = "You" if role == "user" else "I"
                prompt += f"{name}: {content}\n"
            prompt += "\n"
        
        prompt += f"Remember to respond in a friendly, personalized way with clear sentences and good formatting!\n\nYour question: {user_message}\n\nMy friendly response:"
        return prompt
    
    def build_teaching_prompt(self, topic: str, task_type: str) -> str:
        prompts = {
            "quiz": f"""Create an engaging multiple choice quiz about {topic}. Make it fun and educational! Include 5 questions with 4 options each. Add a brief explanation for the correct answer to help students learn.""",
            "flashcard": f"""Create 10 helpful flashcards about {topic}. Make each card clear and easy to understand. Include the term on the front and a simple, helpful definition on the back.""",
            "mindmap": f"""Help visualize {topic} by creating a mind map structure. List the main concepts and break down sub-concepts in an organized way.""",
            "flowchart": """Task: Generate a flowchart for """ + topic + """.

RULES:
1. Output ONLY raw JSON - no explanations, no markdown, no other text
2. Use EXACTLY this JSON structure with no variations:
{"nodes": [{"id": "1", "label": "text", "type": "start|process|decision|end"}, ...], "edges": [{"from": "1", "to": "2", "label": "text"}, ...]}

Example for "making tea":
{"nodes": [{"id": "1", "label": "Start", "type": "start"}, {"id": "2", "label": "Boil water", "type": "process"}, {"id": "3", "label": "Add tea bags?", "type": "decision"}, {"id": "4", "label": "Steep tea", "type": "process"}, {"id": "5", "label": "Add milk?", "type": "decision"}, {"id": "6", "label": "Serve", "type": "process"}, {"id": "7", "label": "End", "type": "end"}], "edges": [{"from": "1", "to": "2", "label": ""}, {"from": "2", "to": "3", "label": ""}, {"from": "3", "to": "4", "label": "Yes"}, {"from": "3", "to": "6", "label": "No"}, {"from": "4", "to": "5", "label": ""}, {"from": "5", "to": "6", "label": "Yes"}, {"from": "5", "to": "6", "label": "No"}, {"from": "6", "to": "7", "label": ""}]}

Now generate for: """ + topic + """. Include 6-10 nodes with at least one decision node. Ensure logical flow from start to end.""",
        }
        return prompts.get(task_type, f"Explain {topic} in a friendly, easy-to-understand way.")