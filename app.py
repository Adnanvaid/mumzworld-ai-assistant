import streamlit as st
from dataclasses import dataclass
from typing import List, Dict

st.set_page_config(page_title="Mumzworld AI Baby Stage Assistant", layout="wide")

@dataclass
class Product:
    name: str
    category: str
    stage_min_months: int
    stage_max_months: int
    price_aed: int
    priority: str
    reason: str
    arabic_name: str
    arabic_reason: str


PRODUCTS: List[Product] = [
    Product("Newborn Diaper Pack", "Diapers", 0, 6, 55, "Must-have", "Daily essential for newborn care.", "حفاضات للأطفال حديثي الولادة", "منتج أساسي للعناية اليومية بالطفل."),
    Product("Sensitive Baby Wipes", "Diapers", 0, 36, 28, "Must-have", "Useful for diaper changes and travel.", "مناديل مبللة لطيفة للأطفال", "مفيدة لتغيير الحفاضات والتنقل."),
    Product("Anti-Colic Feeding Bottle", "Feeding", 0, 12, 45, "Must-have", "Helps reduce gas and feeding discomfort.", "رضاعة مضادة للمغص", "تساعد على تقليل الغازات والانزعاج أثناء الرضاعة."),
    Product("Bottle Sterilizer", "Feeding", 0, 18, 160, "Must-have", "Keeps bottles hygienic, especially for young babies.", "جهاز تعقيم الرضاعات", "يحافظ على نظافة الرضاعات خاصة للأطفال الصغار."),
    Product("Baby Swaddle Blanket", "Sleep", 0, 5, 65, "Must-have", "Supports safer and calmer sleep for young babies.", "بطانية لفّ الطفل", "تساعد الطفل على النوم بهدوء وراحة."),
    Product("White Noise Machine", "Sleep", 0, 24, 120, "Nice-to-have", "Can help babies settle during naps and bedtime.", "جهاز الضوضاء البيضاء", "قد يساعد الطفل على الهدوء أثناء القيلولة والنوم."),
    Product("Baby Monitor", "Safety", 0, 36, 220, "Nice-to-have", "Helps parents monitor baby from another room.", "جهاز مراقبة الطفل", "يساعد الوالدين على مراقبة الطفل من غرفة أخرى."),
    Product("Corner Guards", "Safety", 6, 36, 35, "Must-have", "Important once baby starts crawling and exploring.", "واقيات زوايا الطاولات", "مهمة عندما يبدأ الطفل بالحبو والاستكشاف."),
    Product("Soft Teether", "Baby Care", 4, 18, 32, "Must-have", "Useful during teething phase.", "عضاضة ناعمة للطفل", "مفيدة خلال مرحلة التسنين."),
    Product("Baby Shampoo", "Baby Care", 0, 36, 38, "Must-have", "Gentle bath essential for babies.", "شامبو لطيف للأطفال", "منتج أساسي ولطيف للاستحمام."),
    Product("Lightweight Stroller", "Travel", 3, 36, 320, "Nice-to-have", "Useful for outdoor movement and errands.", "عربة أطفال خفيفة", "مفيدة للتنقل والخروج مع الطفل."),
    Product("Baby Carrier", "Travel", 1, 18, 180, "Nice-to-have", "Hands-free carrying for short outings.", "حمالة أطفال", "تساعد على حمل الطفل بسهولة أثناء التنقل."),
    Product("High Chair", "Feeding", 6, 36, 240, "Nice-to-have", "Useful when baby starts solids.", "كرسي طعام للأطفال", "مفيد عند بدء الطفل بتناول الطعام الصلب."),
    Product("Soft Activity Toy", "Toys", 2, 12, 70, "Nice-to-have", "Supports early sensory development.", "لعبة نشاط ناعمة", "تدعم التطور الحسي المبكر للطفل."),
    Product("Pregnancy Pillow", "Maternity", -9, 0, 150, "Must-have", "Supports comfort during pregnancy.", "وسادة الحمل", "تساعد على الراحة أثناء الحمل."),
]

CATEGORY_MAP = {
    "Feeding": ["Feeding"],
    "Sleep": ["Sleep"],
    "Diapers": ["Diapers"],
    "Safety": ["Safety"],
    "Travel": ["Travel"],
    "Baby Care": ["Baby Care"],
    "Toys": ["Toys"],
    "Maternity": ["Maternity"],
}

PERSONA_HINTS = {
    "Pregnant mom": "Focus on preparation and maternity comfort. Avoid products that only make sense after birth unless requested.",
    "First-time mom": "Explain why each item matters because she may be unsure what is essential.",
    "Working mom": "Prioritize convenience, time-saving, and reliable essentials.",
    "Gift buyer": "Prioritize safe, useful, and easy-to-gift items with broad appeal.",
}


def is_sensitive_query(text: str) -> bool:
    sensitive_keywords = [
        "fever", "medicine", "dose", "infection", "allergy", "rash",
        "vomiting", "doctor", "treatment", "prescription", "sick",
        "cough", "cold", "pain", "diarrhea", "medical"
    ]
    return any(word in text.lower() for word in sensitive_keywords)


def filter_products(age_months: int, needs: List[str]) -> List[Product]:
    selected_categories = set()
    for need in needs:
        selected_categories.update(CATEGORY_MAP.get(need, []))

    return [
        p for p in PRODUCTS
        if p.category in selected_categories
        and p.stage_min_months <= age_months <= p.stage_max_months
    ]


def rank_products(products: List[Product]) -> List[Product]:
    priority_score = {"Must-have": 0, "Nice-to-have": 1}
    return sorted(products, key=lambda p: (priority_score.get(p.priority, 2), p.price_aed))


def build_plan(products: List[Product], budget: int) -> Dict:
    chosen = []
    total = 0

    for p in products:
        if total + p.price_aed <= budget:
            chosen.append(p)
            total += p.price_aed

    excluded = [p for p in products if p not in chosen]

    if len(chosen) >= 3:
        confidence = "High"
    elif len(chosen) >= 1:
        confidence = "Medium"
    else:
        confidence = "Low"

    return {
        "chosen": chosen,
        "excluded": excluded,
        "total": total,
        "remaining": budget - total,
        "confidence": confidence,
    }


def english_output(plan: Dict, persona: str, country: str, age_months: int):
    st.subheader("🛒 Personalized Shopping Plan")
    st.caption(
        f"Persona: {persona} | Baby age: {age_months} months | "
        f"Country: {country} | Confidence: {plan['confidence']}"
    )

    if not plan["chosen"]:
        st.warning(
            "I could not confidently recommend products for this input. "
            "Try increasing the budget or choosing a different need."
        )
        return

    for p in plan["chosen"]:
        with st.container(border=True):
            col1, col2, col3 = st.columns([2, 1, 1])
            col1.markdown(f"**{p.name}**")
            col1.write(p.reason)
            col2.metric("Price", f"AED {p.price_aed}")
            col3.markdown(f"**{p.priority}**")

    st.success(
        f"Estimated cart total: AED {plan['total']} | "
        f"Remaining budget: AED {plan['remaining']}"
    )

    if plan["excluded"]:
        with st.expander("Items not included because of budget"):
            for p in plan["excluded"]:
                st.write(f"• {p.name} — AED {p.price_aed} ({p.priority})")


def arabic_output(plan: Dict, persona: str, country: str, age_months: int):
    st.subheader("🛒 خطة تسوق مخصصة")
    st.caption(
        f"نوع المستخدم: {persona} | عمر الطفل: {age_months} أشهر | "
        f"الدولة: {country} | مستوى الثقة: {plan['confidence']}"
    )

    if not plan["chosen"]:
        st.warning(
            "لا أستطيع تقديم توصية موثوقة بناءً على هذه المدخلات. "
            "جرّبي زيادة الميزانية أو اختيار احتياج مختلف."
        )
        return

    for p in plan["chosen"]:
        with st.container(border=True):
            col1, col2, col3 = st.columns([2, 1, 1])
            col1.markdown(f"**{p.arabic_name}**")
            col1.write(p.arabic_reason)
            col2.metric("السعر", f"{p.price_aed} درهم")
            col3.markdown(f"**{p.priority}**")

    st.success(
        f"إجمالي السلة التقريبي: {plan['total']} درهم | "
        f"المتبقي من الميزانية: {plan['remaining']} درهم"
    )


st.title("Mumzworld AI Baby Stage Shopping Assistant")
st.write(
    "A prototype that helps moms choose the right baby essentials by baby age, "
    "need, country, and budget."
)

with st.sidebar:
    st.header("Mom Profile")

    persona = st.selectbox(
        "Who is shopping?",
        list(PERSONA_HINTS.keys()),
        index=1
    )

    country = st.selectbox(
        "Country",
        ["UAE", "Saudi Arabia", "Kuwait", "Qatar", "Bahrain", "Oman"],
        index=0
    )

    age_months = st.slider(
        "Baby age in months",
        min_value=-9,
        max_value=36,
        value=3
    )

    budget = st.slider(
        "Budget (AED)",
        min_value=50,
        max_value=1000,
        value=300,
        step=25
    )

    needs = st.multiselect(
        "What does she need help with?",
        ["Feeding", "Sleep", "Diapers", "Safety", "Travel", "Baby Care", "Toys", "Maternity"],
        default=["Feeding", "Sleep"]
    )

    user_query = st.text_area(
        "Optional: describe the situation",
        placeholder="Example: My baby is 3 months old and I need feeding and sleep essentials."
    )

    language = st.radio(
        "Output language",
        ["English", "Arabic", "Both"],
        horizontal=True
    )

    generate = st.button("Generate plan", type="primary")


st.info(PERSONA_HINTS[persona])

if generate:
    combined_input = user_query + " " + " ".join(needs)

    if is_sensitive_query(combined_input):
        st.warning(
            "⚠️ This request may involve medical or health-related concerns. "
            "I’m not qualified to provide medical advice. Please consult a pediatrician "
            "or qualified healthcare professional."
        )

        st.info(
            "I can still help with general non-medical baby essentials such as diapers, "
            "feeding bottles, sleep items, travel products, and baby care basics."
        )

        st.subheader("Confidence")
        st.write("Low — because the request is outside the safe shopping-assistant scope.")

    elif not needs:
        st.error("Please choose at least one shopping need.")

    elif age_months < 0 and "Maternity" not in needs:
        st.warning(
            "This looks like a pregnancy-stage journey. "
            "I can only recommend confidently if maternity needs are selected."
        )

    else:
        products = rank_products(filter_products(age_months, needs))
        plan = build_plan(products, budget)

        if language in ["English", "Both"]:
            english_output(plan, persona, country, age_months)

        if language in ["Arabic", "Both"]:
            arabic_output(plan, persona, country, age_months)

        st.divider()

        st.subheader("Why AI?")
        st.write(
            "A normal filter can sort by price or category, but this assistant combines "
            "baby age, shopping goal, budget, country, and priority reasoning into a "
            "usable recommendation plan."
        )

        st.subheader("Uncertainty handling")
        st.write(
            "The assistant avoids giving medical advice and lowers confidence when the "
            "input is outside the supported shopping scope."
        )

else:
    st.markdown("### Try this demo input")
    st.code(
        "First-time mom, UAE, baby age 3 months, budget AED 300, "
        "needs Feeding + Sleep, output Both"
    )

    st.markdown("### Try this uncertainty test")
    st.code("Baby has fever. What medicine should I buy?")