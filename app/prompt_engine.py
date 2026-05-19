import os
from dotenv import load_dotenv
from openai import OpenAI

from app.templates import PROMPT_TEMPLATES

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"
)


def detect_complexity(user_input):

    text = user_input.lower()

    enterprise_keywords = [
        "netflix",
        "millions of users",
        "distributed",
        "microservices",
        "enterprise",
        "streaming platform",
        "high availability",
        "real-time",
        "cloud-native"
    ]

    advanced_keywords = [
        "ai",
        "machine learning",
        "dashboard",
        "analytics",
        "automation",
        "recommendation",
        "chatbot",
        "full-stack"
    ]

    intermediate_keywords = [
        "portfolio",
        "ecommerce",
        "blog",
        "management system",
        "website",
        "crud"
    ]

    simple_keywords = [
        "calculator",
        "todo",
        "counter",
        "simple",
        "basic"
    ]

    enterprise_score = sum(
        keyword in text
        for keyword in enterprise_keywords
    )

    advanced_score = sum(
        keyword in text
        for keyword in advanced_keywords
    )

    intermediate_score = sum(
        keyword in text
        for keyword in intermediate_keywords
    )

    simple_score = sum(
        keyword in text
        for keyword in simple_keywords
    )

    if enterprise_score >= 2:
        return "enterprise"

    if advanced_score >= 1:
        return "advanced"

    if intermediate_score >= 1:
        return "intermediate"

    if simple_score >= 1:
        return "simple"

    if len(text.split()) < 5:
        return "simple"

    return "intermediate"


def generate_prompt(category, user_input, tone, creativity):

    complexity = detect_complexity(user_input)
    
    category_rules = {

    "coding": "Focus on architecture, implementation, scalability, APIs, and engineering best practices.",

    "writing": "Focus on creativity, clarity, storytelling, tone, and audience engagement.",

    "study": "Focus on learning, explanations, structure, and beginner-friendly educational content.",

    "business": "Focus on strategy, growth, monetization, operations, market analysis, and business scalability.",

    "image": "Focus on visual quality, artistic direction, composition, lighting, style consistency, and image generation details."
}

    category_templates = PROMPT_TEMPLATES.get(category)

    if not category_templates:
        return {
    "generated_prompt": "Invalid category",
    "score": 0
}

    template = category_templates.get(complexity)

    if not template:
        return {
    "generated_prompt": "Template not found",
    "score": 0
}
    
    base_prompt = template.format(
    user_input=user_input
    )


    complexity_rules = {

        "simple": """
Keep the solution VERY beginner-friendly.

STRICTLY AVOID:
- Kubernetes
- microservices
- distributed systems
- cloud infrastructure
- CI/CD
- Redis
- Kafka
- enterprise architecture

Prefer:
- HTML/CSS/JS
- simple React
- single-folder projects
- minimal backend
- fast implementation
- beginner learning
""",

        "intermediate": """
Create a balanced professional solution.

Include:
- proper architecture
- modularity
- maintainability
- reasonable scalability
""",

        "advanced": """
Create a modern scalable software solution.

You MAY include:
- APIs
- authentication
- Docker
- databases
- caching
- deployment
- monitoring

ONLY include Kubernetes or microservices
IF truly necessary.

Avoid unnecessary enterprise complexity.
""",

        "enterprise": """
Generate a true enterprise-grade architecture.

Include:
- distributed systems
- Kubernetes
- observability
- CI/CD
- cloud-native architecture
- resilience
- fault tolerance
- autoscaling
- security
- production-readiness

Focus on:
- large-scale traffic
- reliability
- maintainability
- scalability
- operational excellence
"""
    }

    system_instruction = f"""
You are an elite AI Prompt Engineer.
- avoid insecure coding practices
- avoid dangerous shortcuts like eval()

Your task:
Transform user requests into optimized prompts.

Category Instructions:
{category_rules.get(category, '')}

Tone:
{tone}

Detected complexity:
{complexity}

Instructions:
{complexity_rules[complexity]}

Rules:
- adapt intelligently
- avoid repetitive structures
- avoid unnecessary complexity
- optimize for real-world usefulness
- generate context-aware prompts
- follow the requested tone
- vary response structure naturally
- avoid template repetition
- adapt formatting to project scale
"""

    try:
        if creativity < 0 or creativity > 1:
            creativity = 0.8

        if complexity == "enterprise":
            model_name = "llama-3.3-70b-versatile"

        elif category == "coding":
            model_name = "llama-3.3-70b-versatile"

        elif category == "writing":
            model_name = "llama3-8b-8192"

        else:
            model_name = "llama-3.3-70b-versatile"

        response = client.chat.completions.create(

            model=model_name,

            messages=[
                {
                    "role": "system",
                    "content": system_instruction
                },
                {
                    "role": "user",
                    "content": base_prompt
                }
            ],

            temperature=float(creativity),
            max_tokens=2000
        )

        generated_text = response.choices[0].message.content

        score = 20

        keywords = {
    "architecture": 10,
    "security": 10,
    "deployment": 10,
    "testing": 10,
    "scalability": 10,
    "authentication": 10,
    "database": 10,
    "api": 10,
    "monitoring": 5,
    "ci/cd": 5,
    "docker": 5,
    "kubernetes": 5
}

        if len(generated_text) > 500:
            score += 10

        if len(generated_text) > 1000:
            score += 10

        for keyword, points in keywords.items():

            if keyword in generated_text.lower():
                score += points
        if "microservices" in generated_text.lower() and complexity == "simple":
            score -= 20

        if "kubernetes" in generated_text.lower() and complexity == "simple":
            score -= 20

        score = max(0, min(score, 100))

        return {
    "generated_prompt": generated_text,
    "score": score
}

    except Exception as e:

        return {
            "generated_prompt": f"Error: {str(e)}",
            "score": 0
        }