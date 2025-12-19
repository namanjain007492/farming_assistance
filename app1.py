import textwrap
from typing import Dict, Any

import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="AgroNova Smart Farming Assistant (Demo)",
    page_icon="🌿",
    layout="wide",
)

def wrap_text(text: str) -> str:
    lines = []
    for line in text.splitlines():
        if line.strip() == "":
            lines.append("")
        else:
            lines.append(textwrap.fill(line, width=90))
    return "\n".join(lines)

def demo_reply(region: str, crop: str, stage: str, feature: str, details: str) -> str:
    header = (
        f"Farmer context (from your input):\n"
        f"- Region: **{region}**\n"
        f"- Crop: **{crop}**\n"
        f"- Stage: **{stage}**\n"
        f"- Notes: {details}\n\n"
    )

    # One simple template per feature, all properly closed
    if feature == "Crop Recommendation":
        body = (
            "Diagnosis\n"
            "- Your notes suggest worry about rainfall and climate stress.\n"
            "- Small farmers (~3 acres) need crops that survive irregular monsoon.\n\n"
            "Recommendations\n"
            "- Short‑duration rice suited to your local monsoon.\n"
            "- Millets (ragi, bajra) for low rainfall and heat.\n"
            "- Pulses (green gram / black gram) between main crops.\n\n"
            "Why it helps\n"
            "- Short‑duration crops escape late monsoon failure.\n"
            "- Millets and pulses handle dry spells and improve soil.\n\n"
            "Simple next steps\n"
            "- Visit the local agri office for rice/millet varieties.\n"
            "- Plan a mixed layout: main field + border pulses.\n"
        )
    elif feature == "Pest & Disease Management":
        body = (
            "Diagnosis\n"
            "- Your notes show rising pest or disease pressure.\n"
            "- Irregular weather and repeated chemicals can worsen outbreaks.\n\n"
            "Recommendations\n"
            "- Use yellow sticky traps and pheromone traps.\n"
            "- Spray neem oil or NSKE for early‑stage sucking pests.\n"
            "- Remove heavily infested plant parts.\n\n"
            "Why it helps\n"
            "- Traps give early warning and partial control.\n"
            "- Neem and sanitation reduce pests with low cost.\n\n"
            "Simple next steps\n"
            "- Install a few traps and observe catches daily.\n"
            "- Test neem spray on a small patch, then full field.\n"
        )
    elif feature == "Weather‑Based Alerts":
        body = (
            "Diagnosis\n"
            "- The farm faces erratic monsoon and possible heat waves.\n\n"
            "Recommendations\n"
            "- Adjust sowing using 7–10 day weather forecasts.\n"
            "- Use raised beds or broad‑bed furrows in low areas.\n"
            "- Irrigate mornings/evenings during heat waves.\n\n"
            "Why it helps\n"
            "- Matching sowing to rain reduces seed loss.\n"
            "- Better layout cuts waterlogging and root rot.\n\n"
            "Simple next steps\n"
            "- Check a reliable weather app or bulletin daily.\n"
            "- Mark low spots and dig drains before monsoon.\n"
        )
    else:
        body = (
            "Diagnosis\n"
            "- You are seeking general guidance for this feature.\n\n"
            "Recommendations\n"
            "- Combine crops, soil care and simple record‑keeping.\n"
            "- Focus on low‑cost, practical actions this season.\n\n"
            "Why it helps\n"
            "- Small consistent improvements build resilience.\n\n"
            "Simple next steps\n"
            "- Choose one or two suggestions and apply them.\n"
        )

    return wrap_text(header + body)

def build_feedback(region: str, feature: str, prompt: str, output: str) -> pd.DataFrame:
    row: Dict[str, Any] = {
        "Region": region,
        "Feature": feature,
        "Prompt_preview": prompt[:80] + ("..." if len(prompt) > 80 else ""),
        "Region_specific": "Yes" if region.lower() in output.lower() else "Maybe",
        "Has_reasoning": "Yes" if "Why it helps" in output else "Needs more 'why'",
        "Simple_language": "Review manually",
        "Too_generic_or_technical": "Check manually",
    }
    return pd.DataFrame([row])

st.title("🌿 AgroNova Smart Farming Assistant (Demo)")
st.caption("Offline demo – no API key needed, safe for FA‑2 screenshots.")

with st.sidebar:
    st.header("How to use")
    st.markdown("1. Fill inputs.\n2. Click **Get Advice**.\n3. Use the checklist table in your report.")

col1, col2, col3 = st.columns(3)
with col1:
    region = st.selectbox(
        "🌍 Region",
        ["Tamil Nadu, India", "Punjab, India", "Ghana", "Ontario, Canada", "Other"],
        index=0,
    )
with col2:
    crop = st.text_input("🌱 Main Crop", value="paddy")
with col3:
    crop_stage = st.selectbox(
        "📈 Crop Stage",
        ["Planning/Pre‑sowing", "Sowing/Transplanting",
         "Vegetative", "Flowering/Fruiting", "Harvest/Storage"],
    )

feature = st.selectbox(
    "Select Assistant Feature",
    [
        "Crop Recommendation",
        "Pest & Disease Management",
        "Weather‑Based Alerts",
        "Soil & Fertilizer Guidance",
        "Sustainable Farming Tips",
        "Market Price & Selling Advice",
        "Irrigation Scheduling",
        "Post‑Harvest & Storage",
        "Livestock & Mixed Farming Tips",
        "Climate Risk & Adaptation",
        "Farm Budget & Cost Planning",
        "Nutrition & Kitchen-Garden Tips",
    ],
)

st.markdown("### 📝 Describe the farmer’s situation")
details = st.text_area(
    "Example: '3‑acre farmer in Thanjavur, low July rainfall, whitefly on cotton, wants organic and low‑cost control.'",
    height=120,
)

st.markdown("---")

if st.button("🚜 Get Advice (Demo)"):
    if not details.strip():
        st.warning("Please describe the situation so the assistant has context.")
    else:
        user_prompt = (
            f"Region: {region}, Crop: {crop}, Stage: {crop_stage}, "
            f"Feature: {feature}, Details: {details}"
        )
        output = demo_reply(region, crop, crop_stage, feature, details)

        st.subheader("✅ Farming Guidance (Demo)")
        st.markdown(output)

        st.subheader("🔍 Validation Checklist (for FA‑2)")
        df = build_feedback(region, feature, user_prompt, output)
        st.dataframe(df, use_container_width=True)
        st.caption("Use this table in your FA‑2 reflection about quality and reasoning.")

