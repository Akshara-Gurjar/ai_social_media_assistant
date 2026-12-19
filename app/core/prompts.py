
import json

def calendar_prompt(data: dict) -> str:

    return f"""
You are an expert social media marketing strategist.

Create a social media content calendar using these business details:

{json.dumps(data, indent=2, default=str)}

Return ONLY valid JSON in this exact structure:

{{
    "business_name": "Business name",
    "platform": "Platform",
    "calendar": [
        {{
            "date": "2026-12-18",
            "topic": "Post topic",
            "format": "Reel",
            "content_pillar": "Education",
            "objective": "Brand awareness",
            "cta": "Visit us today"
        }}
    ]
}}

Instructions:
1. Generate posts for the complete date range.
2. Follow the requested posting frequency.
3. Use the specified brand tone.
4. Make every post relevant to the target audience.
5. Return valid JSON only.
6. Do not include Markdown code fences or explanations.
"""

def caption_prompt(data: dict) -> str:

    return f"""
You are an expert social media content writer.

Generate {data.get("variations", 3)} different social media
caption variations using these details:

{json.dumps(data, indent=2, default=str)}

Return ONLY valid JSON in this exact structure:

{{
    "platform": "{data.get("platform", "Instagram")}",
    "captions": [
        {{
            "caption": "First engaging caption",
            "hashtags": [
                "#Marketing",
                "#SocialMedia",
                "#Trending",
                "#Brand",
                "#Growth"
            ]
        }},
        {{
            "caption": "Second unique caption",
            "hashtags": [
                "#Business",
                "#DigitalMarketing",
                "#Creative",
                "#Audience",
                "#Engagement"
            ]
        }},
        {{
            "caption": "Third unique caption",
            "hashtags": [
                "#Innovation",
                "#Content",
                "#Online",
                "#Community",
                "#Success"
            ]
        }}
    ]
}}

Instructions:
1. Generate exactly the requested number of variations.
2. Make every caption unique and engaging.
3. Follow the requested brand tone.
4. Make captions relevant to the target audience.
5. Follow the marketing goal.
6. Include a suitable call to action.
7. Generate 5 to 10 relevant hashtags for each caption.
8. Avoid repetitive hashtags.
9. Make content suitable for the selected platform.
10. Return valid JSON only.
11. Do not include Markdown code fences or explanations.
"""