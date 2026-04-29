# Mumzworld AI Baby Stage Shopping Assistant

## Demo

Loom video: (https://www.loom.com/share/964a00a4806541dc8f415fe20546df82)

## Track
Track B: AI-Native Product Intern

## One-paragraph summary
I built a prototype AI shopping assistant for first-time moms on Mumzworld. The assistant takes a mom's situation, baby age, country, budget, and shopping needs, then creates a prioritized baby essentials plan in English and Arabic. It is designed for overwhelmed moms who do not just need more filters, but need help deciding what is actually relevant for their baby stage.

## Prototype access
Run locally:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Discovery
Persona: Aisha, a first-time mom in Dubai with a 3-month-old baby. She wants to buy feeding and sleep essentials but does not know what is must-have versus optional.

Observed problem: baby shopping is not just a search problem. A mom may know the baby age and budget, but not which category matters most or which products are stage-appropriate.

Why this problem matters: it can reduce decision fatigue, improve product discovery, and help new moms move from browsing to confident add-to-cart decisions.

## Why AI
A normal filter can handle category, price, and brand. This problem needs reasoning across baby age, budget, intent, product priority, and language. AI is useful because the user expresses needs naturally, and the assistant translates that into a structured shopping plan with explanations.

## Measurement
Leading indicator for Week 1: add-to-cart rate from AI recommendations.

5% experiment: show the assistant to 5% of new or returning moms browsing baby essentials. Compare against a control group using the normal category/filter experience. Success means higher add-to-cart rate, lower search refinement, or shorter time from landing to cart. Flatlining means no improvement in add-to-cart or users abandoning the assistant after the first input.

## AI usage note
Used ChatGPT to frame the product idea, scope the prototype, generate mock data, and draft the README structure. The product logic and final scope were manually reviewed and simplified for a 5-hour submission.

## Time log
Discovery and problem framing: 60 minutes  
Prototype UI and logic: 120 minutes  
English/Arabic output and uncertainty handling: 60 minutes  
README and measurement plan: 45 minutes  
Loom preparation: 30 minutes

## Tools used
- ChatGPT → ideation, logic structuring, and mock data generation
- Streamlit → building the UI prototype
- Python → implementing filtering, ranking, and budget logic

## Timeline log
- 0–60 min → discovery and problem selection
- 60–180 min → building core prototype
- 180–240 min → adding bilingual output and uncertainty handling
- 240–300 min → README and Loom preparation

## Prompts that mattered
- “Design an AI assistant for baby shopping decisions based on age, budget, and needs”
- “Improve product prioritization logic for baby essentials”
- “Add uncertainty handling for medical-related queries in AI systems”

## Dead ends
- Initially tried a chatbot-style interface, but it produced generic responses
- Tried using only filters, but it did not solve decision-making
- Realized the core problem is prioritization, not product discovery

## Cuts from scope
- Real product API integration
- User personalization using historical data
- Advanced ML/LLM-based recommendation system

## Reflection
- Problem selection matters more than complexity
- AI is most useful when it structures decisions, not just answers queries
- Safety and uncertainty handling are critical in user-facing AI systems