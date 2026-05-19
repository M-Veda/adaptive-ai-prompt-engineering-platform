PROMPT_TEMPLATES = {

    "coding": {

        "simple": """
Create a beginner-friendly software development prompt for:

{user_input}

Requirements:
- simple implementation
- minimal architecture
- easy folder structure
- beginner-friendly explanation
- lightweight tech stack
- avoid over-engineering
""",

        "intermediate": """
Create a professional software development prompt for:

{user_input}

Requirements:
- modular architecture
- maintainable code
- frontend/backend structure
- database integration
- responsive UI
- proper APIs
- testing
""",

        "advanced": """
Create an advanced AI/software engineering prompt for:

{user_input}

Requirements:
- scalable architecture
- AI integrations
- authentication
- APIs
- optimization
- deployment
- performance
- security
""",

        "enterprise": """
Create an enterprise-grade software system design prompt for:

{user_input}

Requirements:
- microservices
- distributed systems
- cloud infrastructure
- Kubernetes
- CI/CD
- observability
- security
- scalability
- production-readiness
"""
    },

    "writing": {

        "simple": """
Generate a simple and engaging writing prompt for:

{user_input}
""",

        "intermediate": """
Generate a high-quality creative writing prompt for:

{user_input}

Include:
- tone
- audience
- storytelling
- emotional engagement
""",

        "advanced": """
Generate a professional content strategy and writing prompt for:

{user_input}

Include:
- branding
- audience psychology
- storytelling
- engagement optimization
- platform adaptation
""",

        "enterprise": """
Generate a large-scale media/content production prompt for:

{user_input}

Include:
- multi-platform strategy
- content pipelines
- brand positioning
- SEO
- audience segmentation
- analytics
"""
    },

    "study": {

        "simple": """
Create a beginner-friendly educational prompt for:

{user_input}
""",

        "intermediate": """
Create a structured educational learning prompt for:

{user_input}

Include:
- explanations
- examples
- practice questions
""",

        "advanced": """
Create an advanced educational mastery prompt for:

{user_input}

Include:
- deep conceptual learning
- problem solving
- applications
- exam preparation
""",

        "enterprise": """
Create a full educational platform/system prompt for:

{user_input}

Include:
- LMS architecture
- adaptive learning
- analytics
- scalability
- multi-user systems
"""
    }
}