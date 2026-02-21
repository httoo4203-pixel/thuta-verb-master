import streamlit as st
import csv

st.set_page_config(page_title="Thuta's 3000 Verb Master", page_icon="📈")

# --- CSV ဖတ်မယ့် Function ---
def search_verb(word):
    try:
        with open('verbs.csv', mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row['v1'] == word:
                    return row
        return None
    except FileNotFoundError:
        return "NoFile"

st.title("📈 Mega Verb Hub (3000 Words)")
st.write("Offline စနစ်ဖြင့် အလုံး ၃၀၀၀ ကျော်ကို ရှာဖွေနိုင်ပါပြီ။")

v1_input = st.text_input("Enter Verb (V1):").strip().lower()

if v1_input:
    result = search_verb(v1_input)
    
    if result == "NoFile":
        st.error("Error: 'verbs.csv' ဖိုင်ကို မတွေ့ပါ။ ဖိုင်ဆောက်ထားဖို့ လိုအပ်ပါတယ်။")
    elif result:
        st.success(f"Found in Database: {v1_input.upper()}")
        c1, c2, c3 = st.columns(3)
        c1.metric("V2", result['v2'])
        c2.metric("V3", result['v3'])
        c3.metric("Ving", result['ving'])
    else:
        # Regular Rule Logic
        v2 = v3 = v1_input + "ed" if not v1_input.endswith('e') else v1_input + "d"
        ving = v1_input + "ing" if not v1_input.endswith('e') else v1_input[:-1] + "ing"
        st.info("Using Grammar Rules (Database ထဲမှာ မရှိပါ)")
        
        c1, c2, c3 = st.columns(3)
        c1.metric("V2", v2)
        c2.metric("V3", v3)
        c3.metric("Ving", ving)
