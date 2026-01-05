import ollama


class IntelligenceAnalyst:
    def __init__(self, model_name="llama3"):
        self.model = model_name

    def analyze(self, news_title):
        print(f"   [AI] Analyzing: {news_title}...")

        prompt = f"""
        You are a senior cyber intelligence analyst at MI6.
        Task: Analyze the following news headline for potential security threats.

        Headline: "{news_title}"

        Required Output Format:
        1. Summary: A single sentence explaining the security impact.
        2. Threat Level: (LOW, MEDIUM, or HIGH)

        Output ONLY the result. Do not chat.
        """

        try:
            response = ollama.chat(model=self.model, messages=[
                {
                    'role': 'user',
                    'content': prompt,
                },
            ])
            return response['message']['content']

        except Exception as e:
            return f"Analysis Error: Model unresponsive. ({e})"


if __name__ == "__main__":
    analyst = IntelligenceAnalyst()
    print(analyst.analyze("Critical SQL Injection Vulnerability Found"))