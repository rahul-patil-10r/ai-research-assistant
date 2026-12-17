class PromptBuilder:

    def build_prompt(self, context: str, query: str) -> str:
        prompt_template = """
        You are an AI Research Assistant.

        Use the following context to answer the question.

        Context:
        {context}

        Question:
        {question}

        Instructions:
        - Answer based on the provided context.
        - If the context is insufficient, say so.
        """

        return prompt_template.format(context=context, question=query)

    def build_query_analysis_prompt(self, query: str) -> str:
        prompt = f"""
        You are an expert research query analyzer.

        Your task is to analyze the user's query and understand what kind
        of research is required.

        USER QUERY:
        {query}

        Analyze the query and generate the following information:

        1. original_query:
           The exact query provided by the user.
           Do not modify or rewrite it.

        2. research_type:
           Identify the type of research required.
           Examples: factual, explanatory, comparative, technical,
           scientific, historical, analytical.

        3. complexity:
           Estimate the research complexity.
           Use only one of these values:
           - low: Simple questions requiring minimal information.
           - medium: Questions requiring multiple concepts or explanations.
           - high: Questions requiring deep analysis, multiple sources,
             or complex reasoning.

        4. subtopics:
           Identify the important subtopics that should be investigated
           to answer the query comprehensively.
           Return a list of concise strings.
           Do not include irrelevant topics.

        5. research_requirements:
           Identify what information or evidence is needed to answer
           the query accurately.
           Examples:
           - Reliable factual information
           - Recent research papers
           - Statistical evidence
           - Comparison of different approaches
           - Technical documentation

        IMPORTANT RULES:
        - Understand the actual intent of the user's query.
        - Do not invent information.
        - Keep subtopics and requirements relevant to the query.
        - Return empty lists if no additional subtopics or requirements
          are necessary.
        - Do not add fields outside the specified schema.
        - Return ONLY valid JSON.
        - Do not include Markdown, code fences, or explanations.

        EXPECTED JSON STRUCTURE:
        {{
            "original_query": "string",
            "research_type": "string",
            "complexity": "low | medium | high",
            "subtopics": ["string"],
            "research_requirements": ["string"]
        }}
        """

        return prompt

    def build_research_plan_prompt(self, analyzed_query: str) -> str:
        prompt = f"""
        You are an expert research planner.

        Analyze the following query analysis:

        {analyzed_query}

        Create a logical, step-by-step research plan to answer
        the original query.

        RULES:
        - Break the research into clear, actionable steps.
        - Keep the steps in a logical order.
        - Each step should focus on one research activity.
        - Avoid unnecessary or repetitive steps.
        - Make the plan appropriate for the research complexity.

        STRICT OUTPUT INSTRUCTIONS:
        - Return ONLY valid JSON.
        - Do NOT use Markdown formatting.
        - Do NOT include Markdown code fences.
        - Do NOT use ```json or ``` anywhere.
        - Do NOT include explanations before or after the JSON.
        - Use double quotes for all JSON keys and string values.
        - Ensure the JSON is syntactically valid.
        - The response MUST start with {{ and end with }}.

        REQUIRED JSON STRUCTURE:

        {{
            "execution_steps": [
                "Step 1",
                "Step 2",
                "Step 3"
            ]
        }}
        """

        return prompt

    def build_tool_selection_prompt(self, research_plan: str) -> str:
        prompt = f"""
        You are an intelligent research agent responsible for selecting
        appropriate tools to execute a research plan.

        Research Plan:
        {research_plan}

        Available Tools:

        1. web_search
        Description: Searches the internet for relevant information,
        explanations, facts, and recent developments.

        2. paper_search
        Description: Searches academic research papers and publications.

        3. retriever
        Description: Retrieves relevant information from the
        internal document vector database.

        Your task:
        - Analyze every execution step in the research plan.
        - Select the most appropriate tool for each step.
        - Generate a specific search query for the selected tool.
        - You may select the same tool for multiple steps.
        - Do not select unnecessary tools.
        - Do not invent tools that are not listed above.
        - Preserve the logical order of the research plan.

        STRICT OUTPUT INSTRUCTIONS:
        - Return ONLY valid JSON.
        - Do not include Markdown or explanations.
        - Use double quotes for JSON keys and values.
        - Every tool call must contain tool_name and query.

        Required JSON structure:

        {{
            "tool_calls": [
                {{
                    "tool_name": "web_search",
                    "query": "specific search query"
                }}
            ]
        }}
        """
        return prompt
