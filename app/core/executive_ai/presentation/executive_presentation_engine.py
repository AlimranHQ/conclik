from app.core.executive_ai.generator.executive_brief_generator import ExecutiveBriefGenerator


class ExecutivePresentationEngine:

    def present(self, question, audience="enterprise"):

        brief = ExecutiveBriefGenerator().generate(question)

        return {

            "status": "presentation_ready",

            "audience": audience,

            "title": brief["title"],

            "highlights": [

                "Enterprise Architecture",

                "Security & Privacy",

                "AI Capability",

                "Scalable Deployment",

                "Future Evolution"

            ],

            "trust_points": [

                "Zero Trust Architecture",

                "Data Sovereignty",

                "Evidence Based Intelligence",

                "Human Controlled Automation"

            ],

            "business_value": [

                "Operational Intelligence",

                "Enterprise Decision Support",

                "AI Platform Independence"

            ],

            "brief": brief

        }
