import streamlit as st
import pandas as pd
import requests
from bs4 import BeautifulSoup
from datetime import datetime
import concurrent.futures
import re
import urllib3

# Architectural Rule #3: Suppress insecure connection log pollution for unaligned SSL chains
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Full Master Institutional Core Dataset containing exactly 121 entries
def get_absolute_master_dataset():
    return pd.DataFrame([
        # === I. INDIAN INSTITUTES OF TECHNOLOGY (IITs) ===
        {"S.No": 1, "Institute": "IIT Kharagpur", "Career_Portal": "https://www.iitkgp.ac.in", "State": "West Bengal"},
        {"S.No": 2, "Institute": "IIT Bombay", "Career_Portal": "https://www.iitb.ac.in", "State": "Maharashtra"},
        {"S.No": 3, "Institute": "IIT Madras", "Career_Portal": "https://www.iitm.ac.in", "State": "Tamil Nadu"},
        {"S.No": 4, "Institute": "IIT Kanpur", "Career_Portal": "https://www.iitk.ac.in", "State": "Uttar Pradesh"},
        {"S.No": 5, "Institute": "IIT Delhi", "Career_Portal": "https://home.iitd.ac.in", "State": "Delhi"},
        {"S.No": 6, "Institute": "IIT Guwahati", "Career_Portal": "https://www.iitg.ac.in", "State": "Assam"},
        {"S.No": 7, "Institute": "IIT Roorkee", "Career_Portal": "https://iitr.ac.in", "State": "Uttarakhand"},
        {"S.No": 8, "Institute": "IIT Ropar", "Career_Portal": "https://www.iitrpr.ac.in", "State": "Punjab"},
        {"S.No": 9, "Institute": "IIT Bhubaneswar", "Career_Portal": "https://www.iitbbs.ac.in", "State": "Odisha"},
        {"S.No": 10, "Institute": "IIT Gandhinagar", "Career_Portal": "https://iitgn.ac.in", "State": "Gujarat"},
        {"S.No": 11, "Institute": "IIT Hyderabad", "Career_Portal": "https://iith.ac.in", "State": "Telangana"},
        {"S.No": 12, "Institute": "IIT Jodhpur", "Career_Portal": "https://iitj.ac.in", "State": "Rajasthan"},
        {"S.No": 13, "Institute": "IIT Patna", "Career_Portal": "https://www.iitp.ac.in", "State": "Bihar"},
        {"S.No": 14, "Institute": "IIT Indore", "Career_Portal": "https://www.iiti.ac.in", "State": "Madhya Pradesh"},
        {"S.No": 15, "Institute": "IIT Mandi", "Career_Portal": "https://www.iitmandi.ac.in", "State": "Himachal Pradesh"},
        {"S.No": 16, "Institute": "IIT BHU", "Career_Portal": "https://iitbhu.ac.in", "State": "Uttar Pradesh"},
        {"S.No": 17, "Institute": "IIT Palakkad", "Career_Portal": "https://iitpkd.ac.in", "State": "Kerala"},
        {"S.No": 18, "Institute": "IIT Tirupati", "Career_Portal": "https://iittp.ac.in", "State": "Andhra Pradesh"},
        {"S.No": 19, "Institute": "IIT Dhanbad (ISM)", "Career_Portal": "https://www.iitism.ac.in", "State": "Jharkhand"},
        {"S.No": 20, "Institute": "IIT Bhilai", "Career_Portal": "https://www.iitbhilai.ac.in", "State": "Chhattisgarh"},
        {"S.No": 21, "Institute": "IIT Goa", "Career_Portal": "https://iitgoa.ac.in", "State": "Goa"},
        {"S.No": 22, "Institute": "IIT Jammu", "Career_Portal": "https://iitjammu.ac.in", "State": "Jammu & Kashmir"},
        {"S.No": 23, "Institute": "IIT Dharwad", "Career_Portal": "https://www.iitdh.ac.in", "State": "Karnataka"},

        # === II. IISc & IISERs ===
        {"S.No": 24, "Institute": "Indian Institute of Science (IISc)", "Career_Portal": "https://iisc.ac.in", "State": "Karnataka"},
        {"S.No": 25, "Institute": "IISER Kolkata", "Career_Portal": "https://www.iiserkol.ac.in", "State": "West Bengal"},
        {"S.No": 26, "Institute": "IISER Pune", "Career_Portal": "https://www.iiserpune.ac.in", "State": "Maharashtra"},
        {"S.No": 27, "Institute": "IISER Mohali", "Career_Portal": "https://www.iisermohali.ac.in", "State": "Punjab"},
        {"S.No": 28, "Institute": "IISER Bhopal", "Career_Portal": "https://main.iiserb.ac.in", "State": "Madhya Pradesh"},
        {"S.No": 29, "Institute": "IISER Thiruvananthapuram", "Career_Portal": "https://www.iisertvm.ac.in", "State": "Kerala"},
        {"S.No": 30, "Institute": "IISER Tirupati", "Career_Portal": "https://www.iisertirupati.ac.in", "State": "Andhra Pradesh"},
        {"S.No": 31, "Institute": "IISER Berhampur", "Career_Portal": "https://www.iiserbpr.ac.in", "State": "Odisha"},

        # === III. NATIONAL INSTITUTES OF TECHNOLOGY (NITs) ===
        {"S.No": 32, "Institute": "NIT Trichy", "Career_Portal": "https://www.nitt.edu", "State": "Tamil Nadu"},
        {"S.No": 33, "Institute": "NIT Karnataka (Surathkal)", "Career_Portal": "https://www.nitk.ac.in", "State": "Karnataka"},
        {"S.No": 34, "Institute": "NIT Rourkela", "Career_Portal": "https://nitrkl.ac.in", "State": "Odisha"},
        {"S.No": 35, "Institute": "VNIT Nagpur", "Career_Portal": "https://vnit.ac.in", "State": "Maharashtra"},
        {"S.No": 36, "Institute": "NIT Warangal", "Career_Portal": "https://www.nitw.ac.in", "State": "Telangana"},
        {"S.No": 37, "Institute": "MNNIT Allahabad", "Career_Portal": "https://mnnit.ac.in", "State": "Uttar Pradesh"},
        {"S.No": 38, "Institute": "NIT Calicut", "Career_Portal": "https://nitc.ac.in", "State": "Kerala"},
        {"S.No": 39, "Institute": "MANIT Bhopal", "Career_Portal": "https://www.manit.ac.in", "State": "Madhya Pradesh"},
        {"S.No": 40, "Institute": "SVNIT Surat", "Career_Portal": "https://www.svnit.ac.in", "State": "Gujarat"},
        {"S.No": 41, "Institute": "MNIT Jaipur", "Career_Portal": "https://mnit.ac.in", "State": "Rajasthan"},
        {"S.No": 42, "Institute": "NIT Silchar", "Career_Portal": "http://www.nits.ac.in", "State": "Assam"},
        {"S.No": 43, "Institute": "NIT Durgapur", "Career_Portal": "https://nitdgp.ac.in", "State": "West Bengal"},
        {"S.No": 44, "Institute": "NIT Jalandhar", "Career_Portal": "https://www.nitj.ac.in", "State": "Punjab"},
        {"S.No": 45, "Institute": "NIT Jamshedpur", "Career_Portal": "https://www.nitjsr.ac.in", "State": "Jharkhand"},
        {"S.No": 46, "Institute": "NIT Kurukshetra", "Career_Portal": "https://nitkkr.ac.in", "State": "Haryana"},
        {"S.No": 47, "Institute": "NIT Patna", "Career_Portal": "https://www.nitp.ac.in", "State": "Bihar"},
        {"S.No": 48, "Institute": "NIT Raipur", "Career_Portal": "http://www.nitrr.ac.in", "State": "Chhattisgarh"},
        {"S.No": 49, "Institute": "NIT Srinagar", "Career_Portal": "https://nitsri.ac.in", "State": "Jammu & Kashmir"},
        {"S.No": 50, "Institute": "NIT Agartala", "Career_Portal": "https://www.nita.ac.in", "State": "Tripura"},
        {"S.No": 51, "Institute": "NIT Meghalaya", "Career_Portal": "https://www.nitmeghalaya.in", "State": "Meghalaya"},
        {"S.No": 52, "Institute": "NIT Manipur", "Career_Portal": "https://www.nitmanipur.ac.in", "State": "Manipur"},
        {"S.No": 53, "Institute": "NIT Mizoram", "Career_Portal": "https://www.nitmz.ac.in", "State": "Mizoram"},
        {"S.No": 54, "Institute": "NIT Nagaland", "Career_Portal": "https://nitnagaland.ac.in", "State": "Nagaland"},
        {"S.No": 55, "Institute": "NIT Arunachal Pradesh", "Career_Portal": "https://nitap.ac.in", "State": "Arunachal Pradesh"},
        {"S.No": 56, "Institute": "NIT Goa", "Career_Portal": "https://nitgoa.ac.in", "State": "Goa"},
        {"S.No": 57, "Institute": "NIT Puducherry", "Career_Portal": "https://www.nitpy.ac.in", "State": "Puducherry"},
        {"S.No": 58, "Institute": "NIT Sikkim", "Career_Portal": "https://nitsikkim.ac.in", "State": "Sikkim"},
        {"S.No": 59, "Institute": "NIT Uttarakhand", "Career_Portal": "https://www.nituk.ac.in", "State": "Uttarakhand"},
        {"S.No": 60, "Institute": "NIT Andhra Pradesh", "Career_Portal": "https://www.nitandhra.ac.in", "State": "Andhra Pradesh"},
        {"S.No": 61, "Institute": "IIEST Shibpur", "Career_Portal": "https://www.iiests.ac.in", "State": "West Bengal"},

        # === IV. IIITs ===
        {"S.No": 62, "Institute": "ABV-IIITM Gwalior", "Career_Portal": "https://www.iiitm.ac.in", "State": "Madhya Pradesh"},
        {"S.No": 63, "Institute": "IIIT Allahabad", "Career_Portal": "https://www.iiita.ac.in", "State": "Uttar Pradesh"},
        {"S.No": 64, "Institute": "IIITDM Jabalpur", "Career_Portal": "https://www.iiitdmj.ac.in", "State": "Madhya Pradesh"},
        {"S.No": 65, "Institute": "IIITDM Kancheepuram", "Career_Portal": "https://www.iiitdm.ac.in", "State": "Tamil Nadu"},
        {"S.No": 66, "Institute": "IIITDM Kurnool", "Career_Portal": "https://iiitk.ac.in", "State": "Andhra Pradesh"},
        {"S.No": 67, "Institute": "IIIT Sri City", "Career_Portal": "https://www.iiits.ac.in", "State": "Andhra Pradesh"},
        {"S.No": 68, "Institute": "IIIT Vadodara", "Career_Portal": "https://iiitvadodara.ac.in", "State": "Gujarat"},
        {"S.No": 69, "Institute": "IIIT Guwahati", "Career_Portal": "https://www.iiitg.ac.in", "State": "Assam"},
        {"S.No": 70, "Institute": "IIIT Kota", "Career_Portal": "https://iiitkota.ac.in", "State": "Rajasthan"},
        {"S.No": 71, "Institute": "IIIT Kalyani", "Career_Portal": "https://iiitkalyani.ac.in", "State": "West Bengal"},
        {"S.No": 72, "Institute": "IIIT Una", "Career_Portal": "https://www.iiituna.ac.in", "State": "Himachal Pradesh"},
        {"S.No": 73, "Institute": "IIIT Lucknow", "Career_Portal": "https://iiitl.ac.in", "State": "Uttar Pradesh"},
        {"S.No": 74, "Institute": "IIIT Dharwad", "Career_Portal": "https://iiitdwd.ac.in", "State": "Karnataka"},
        {"S.No": 75, "Institute": "IIIT Kottayam", "Career_Portal": "https://www.iiitkottayam.ac.in", "State": "Kerala"},
        {"S.No": 76, "Institute": "IIIT Senapati", "Career_Portal": "http://www.iiitmanipur.ac.in", "State": "Manipur"},
        {"S.No": 77, "Institute": "IIIT Nagpur", "Career_Portal": "https://www.iiitn.ac.in", "State": "Maharashtra"},
        {"S.No": 78, "Institute": "IIIT Pune", "Career_Portal": "https://www.iiitp.ac.in", "State": "Maharashtra"},
        {"S.No": 79, "Institute": "IIIT Ranchi", "Career_Portal": "https://www.iiitranchi.ac.in", "State": "Jharkhand"},
        {"S.No": 80, "Institute": "IIIT Surat", "Career_Portal": "http://www.iiitsurat.ac.in", "State": "Gujarat"},
        {"S.No": 81, "Institute": "IIIT Bhopal", "Career_Portal": "https://www.iiitbhopal.ac.in", "State": "Madhya Pradesh"},
        {"S.No": 82, "Institute": "IIIT Bhagalpur", "Career_Portal": "https://www.iiitbh.ac.in", "State": "Bihar"},
        {"S.No": 83, "Institute": "IIIT Agartala", "Career_Portal": "https://www.iiitagartala.ac.in", "State": "Tripura"},
        {"S.No": 84, "Institute": "IIIT Raichur", "Career_Portal": "https://iiitr.ac.in", "State": "Karnataka"},
        {"S.No": 85, "Institute": "IIIT Oney", "Career_Portal": "https://iiitk.ac.in", "State": "Andhra Pradesh"},

        # === V. CENTRAL UNIVERSITIES ===
        {"S.No": 86, "Institute": "University of Hyderabad (UoH)", "Career_Portal": "https://uohyd.ac.in", "State": "Telangana"},
        {"S.No": 87, "Institute": "Banaras Hindu University (BHU)", "Career_Portal": "https://www.bhu.ac.in", "State": "Uttar Pradesh"},
        {"S.No": 88, "Institute": "Delhi University (DU)", "Career_Portal": "http://work.du.ac.in", "State": "Delhi"},
        {"S.No": 89, "Institute": "Jawaharlal Nehru University (JNU)", "Career_Portal": "https://www.jnu.ac.in", "State": "Delhi"},
        {"S.No": 90, "Institute": "Aligarh Muslim University (AMU)", "Career_Portal": "https://www.amu.ac.in", "State": "Uttar Pradesh"},
        {"S.No": 91, "Institute": "Visva-Bharati University", "Career_Portal": "https://www.visvabharati.ac.in", "State": "West Bengal"},
        {"S.No": 92, "Institute": "Pondicherry University", "Career_Portal": "https://www.pondiuni.edu.in", "State": "Puducherry"},
        {"S.No": 93, "Institute": "North-Eastern Hill University (NEHU)", "Career_Portal": "https://nehu.ac.in", "State": "Meghalaya"},
        {"S.No": 94, "Institute": "Tezpur University", "Career_Portal": "http://www.tezu.ernet.in", "State": "Assam"},
        {"S.No": 95, "Institute": "Central University of Rajasthan", "Career_Portal": "https://www.curaj.ac.in", "State": "Rajasthan"},
        {"S.No": 96, "Institute": "Central University of Punjab", "Career_Portal": "https://cup.edu.in", "State": "Punjab"},
        {"S.No": 97, "Institute": "Central University of Tamil Nadu", "Career_Portal": "https://cutn.ac.in", "State": "Tamil Nadu"},
        {"S.No": 98, "Institute": "Central University of South Bihar", "Career_Portal": "https://www.cusb.ac.in", "State": "Bihar"},
        {"S.No": 99, "Institute": "Central University of Kerala", "Career_Portal": "https://cukerala.ac.in", "State": "Kerala"},
        {"S.No": 100, "Institute": "Central University of Karnataka", "Career_Portal": "https://www.cuk.ac.in", "State": "Karnataka"},
        {"S.No": 101, "Institute": "Central University of Gujarat", "Career_Portal": "https://www.cug.ac.in", "State": "Gujarat"},
        {"S.No": 102, "Institute": "Central University of Jharkhand", "Career_Portal": "http://cuj.ac.in", "State": "Jharkhand"},
        {"S.No": 103, "Institute": "Central University of Haryana", "Career_Portal": "http://www.cuh.ac.in", "State": "Haryana"},
        {"S.No": 104, "Institute": "Central University of Himachal Pradesh", "Career_Portal": "http://www.cuhimachal.ac.in", "State": "Himachal Pradesh"},
        {"S.No": 105, "Institute": "Central University of Jammu", "Career_Portal": "http://www.cujammu.ac.in", "State": "Jammu & Kashmir"},
        {"S.No": 106, "Institute": "Central University of Kashmir", "Career_Portal": "http://www.cukashmir.ac.in", "State": "Jammu & Kashmir"},
        {"S.No": 107, "Institute": "Central University of Odisha", "Career_Portal": "http://cuo.ac.in", "State": "Odisha"},
        {"S.No": 108, "Institute": "Jamia Millia Islamia", "Career_Portal": "https://www.jmi.ac.in", "State": "Delhi"},

        # === VI. SPECIALIZED & AUTONOMOUS CENTRAL RESEARCH INSTITUTES ===
        {"S.No": 109, "Institute": "IIPE", "Career_Portal": "https://www.iipe.ac.in", "State": "Andhra Pradesh"},
        {"S.No": 110, "Institute": "RGIPT", "Career_Portal": "https://www.rgipt.ac.in", "State": "Uttar Pradesh"},
        {"S.No": 111, "Institute": "SPA Delhi", "Career_Portal": "http://spa.ac.in", "State": "Delhi"},
        {"S.No": 112, "Institute": "SPA Bhopal", "Career_Portal": "http://spabhopal.ac.in", "State": "Madhya Pradesh"},
        {"S.No": 113, "Institute": "SPA Vijayawada", "Career_Portal": "http://www.spav.ac.in", "State": "Andhra Pradesh"},
        {"S.No": 114, "Institute": "NIAMT Ranchi", "Career_Portal": "https://www.niamt.ac.in", "State": "Jharkhand"},
        {"S.No": 115, "Institute": "NIFTEM Kundli", "Career_Portal": "https://www.niftem.ac.in", "State": "Haryana"},
        {"S.No": 116, "Institute": "NIFTEM Thanjavur", "Career_Portal": "https://www.niftem-t.ac.in", "State": "Tamil Nadu"},
        {"S.No": 117, "Institute": "ISI Kolkata", "Career_Portal": "https://www.isical.ac.in", "State": "West Bengal"},
        {"S.No": 118, "Institute": "TIFR Mumbai", "Career_Portal": "https://www.tifr.res.in", "State": "Maharashtra"},
        {"S.No": 119, "Institute": "TIFR CAM Bangalore", "Career_Portal": "https://www.tifrbng.res.in", "State": "Karnataka"},
        {"S.No": 120, "Institute": "IMSc Chennai", "Career_Portal": "https://www.imsc.res.in", "State": "Tamil Nadu"},
        {"S.No": 121, "Institute": "HRI Allahabad", "Career_Portal": "https://www.hri.res.in", "State": "Uttar Pradesh"}
    ])

# Architectural Rule #1 & #2: Multi-Step Discovery Strategy + Secure ETL Core Parser
def pipeline_probe_and_etl(base_url, anchor_keywords):
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
    }
    
    sub_paths = [
        "/careers", "/recruitment", "/jobs", "/vacancies", 
        "/career", "/faculty-recruitment", "/other/jobs", "/en/careers"
    ]
    
    response = None
    resolved_target_url = base_url
    
    # STEP A: Iteratively scan common sub-paths using short 4-second constraints
    for path in sub_paths:
        test_url = base_url.rstrip('/') + path
        try:
            res = requests.get(test_url, headers=headers, timeout=4, verify=False)
            # Guard Strategy: Confirm successful retrieval and skip obvious false error indices
            if res.status_code == 200 and "404" not in res.text.lower() and "not found" not in res.text.lower():
                response = res
                resolved_target_url = test_url
                break
        except Exception:
            continue
            
    # STEP B: Core Fallback Mode to clear parent structural link via 6-second restriction
    if response is None:
        try:
            response = requests.get(base_url, headers=headers, timeout=6, verify=False)
            resolved_target_url = base_url
        except requests.exceptions.Timeout:
            return "Offline (Timeout Exception)", base_url
        except Exception:
            return "Offline (Secure Access Blocked)", base_url

    # Architectural Rule #3: Shielding from common deployment errors and structural redirects
    if response.status_code != 200:
        return f"Offline (HTTP Error {response.status_code})", resolved_target_url
        
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # ETL Data Cleaning Strategy: Consolidate spaced layouts to pure lower strings
    clean_text = " ".join(soup.get_text().split())
    text_lower = clean_text.lower()
    
    if "404" in text_lower or "not found" in text_lower or "directory not found" in text_lower:
        return "Offline (False 404 Intercepted)", resolved_target_url
        
    # Check for active structural notification identifiers
    triggered_indicators = [key for key in anchor_keywords if key.lower() in text_lower]
    
    if triggered_indicators:
        # Evaluate Advertisement Structural Scope Category
        ad_scope = "🔄 Rolling Ad" if "rolling" in text_lower else "📅 Term Call"
        
        # Regex Core Sequence: Extract Advertisement Reference IDs
        advt_no = "N/A"
        advt_patterns = [
            r'(?:advt\.?\s*no\.?:?|advertisement\s*no\.?:?)\s*([A-Za-z0-9\/\-\_\:\(\)]+)',
            r'(?:[A-Z]{3,}\/[A-Z0-9\/\-\_]+)'
        ]
        for pattern in advt_patterns:
            match = re.search(pattern, text_lower, re.IGNORECASE)
            if match:
                advt_no = match.group(0).upper()
                break
                
        # Regex Core Sequence: Isolate contextual calendar dates
        context_date = "N/A"
        date_patterns = [
            r'(\d{1,2}[\/\.\-]\d{1,2}[\/\.\-]\d{2,4})',
            r'(\d{1,2}\s+(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\s+\d{4})'
        ]
        isolated_dates = []
        for pattern in date_patterns:
            matches = re.findall(pattern, text_lower, re.IGNORECASE)
            if matches:
                isolated_dates.extend(matches)
        if isolated_dates:
            context_date = " | ".join(list(set(isolated_dates[:2])))

        return f"🟢 MATCH | {ad_scope} | Ref: {advt_no} | Timestamps: {context_date}", resolved_target_url
    else:
        return "No Active Recruitment Indicators Detected", resolved_target_url

# Architectural Rule #4: Streamlit UI Framework Setup Config
st.set_page_config(page_title="National Faculty Monitor", layout="wide")
st.title("🛡️ Institutional Core Career Discovery Pipeline (121 Roster)")
st.write("Dynamic two-step crawler designed to bypass science string limits by parsing recruitment framework architectures.")

# State Management Initialization Cache Layout 
if 'scraped_matrix' not in st.session_state:
    master_df = get_absolute_master_dataset()
    master_df['Status'] = "Idle (Standing By)"
    master_df['Resolved Target URL'] = master_df['Career_Portal']
    master_df['Last Scanned Tracking'] = "Never Checked"
    st.session_state.scraped_matrix = master_df

# Sidebar Parametric Custom Filters Control Configuration 
st.sidebar.header("⚙️ Pipeline Configuration")
anchors_input = st.sidebar.text_area(
    "Structural Pattern Matching Keys:", 
    "Faculty Recruitment, Assistant Professor, Associate Professor, Advertisement, Advt No, Special Recruitment Drive, Rolling Advertisement"
)
anchor_keywords = [a.strip() for a in anchors_input.split(",")]

st.sidebar.markdown("---")
st.sidebar.subheader("🕹️ Operational Deck")

working_df = st.session_state.scraped_matrix.copy()

# Advanced Dataframe Color Conditionally Coded Mapping Routine
def apply_architectural_styling(row):
    status_field = str(row['Status'])
    if "🟢 MATCH" in status_field:
        if "Rolling" in status_field:
            return ['background-color: #ecfdf5; color: #065f46; font-weight: bold; border-left: 5px solid #10b981;'] * len(row)
        return ['background-color: #fefacc; color: #854d0e; font-weight: bold; border-left: 5px solid #eab308;'] * len(row)
    elif "Offline" in status_field:
        return ['color: #94a3b8; font-style: italic; background-color: #f8fafc;'] * len(row)
    return [''] * len(row)

# Render Global Structural Layout Grid Interactive Element
dataframe_grid_data = st.dataframe(
    working_df.style.apply(apply_architectural_styling, axis=1),
    use_container_width=True,
    hide_index=True,
    height=620,
    on_select="rerun",
    selection_mode="multi-row",
    column_config={
        "Career_Portal": st.column_config.LinkColumn("Input Root Base URL", display_text="Domain Link ↗"),
        "Resolved Target URL": st.column_config.LinkColumn("Actual Scraped URL Link", display_text="Scraped Target ↗"),
        "S.No": st.column_config.NumberColumn("S.No", format="%d")
    }
)

captured_selections = dataframe_grid_data.selection.rows

# TARGETED CONCURRENT WORKERS SELECTION SECTOR
if len(captured_selections) > 0:
    st.sidebar.info(f"Selection State: **{len(captured_selections)} Portals Anchored**")
    if st.sidebar.button("🔍 Run Scan Over Selection Only", type="primary"):
        with st.spinner("Processing selection meta-parsers..."):
            for index in captured_selections:
                root_url = working_df.iloc[index]['Career_Portal']
                updated_status, verified_target = pipeline_probe_and_etl(root_url, anchor_keywords)
                
                working_df.iloc[index, working_df.columns.get_loc('Status')] = updated_status
                working_df.iloc[index, working_df.columns.get_loc('Resolved Target URL')] = verified_target
                working_df.iloc[index, working_df.columns.get_loc('Last Scanned Tracking')] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                
            st.session_state.scraped_matrix = working_df
            st.rerun()

st.sidebar.markdown("---")

# GLOBAL CONCURRENT FUTURES PIPELINE RUNTIME CONTROLLER (15 MAX WORKERS LIMIT)
if st.sidebar.button("🚀 Execute Global Roster Scan (All 121 Sites)"):
    with st.spinner("Executing thread-pool distribution over 121 target endpoints..."):
        base_urls_roster = working_df['Career_Portal'].tolist()
        assigned_status_list = []
        resolved_url_list = []
        
        # Max Workers capped at 15 to secure balanced thread concurrency across environments
        with concurrent.futures.ThreadPoolExecutor(max_workers=15) as scheduler:
            active_threads_map = {
                scheduler.submit(pipeline_probe_and_etl, target, anchor_keywords): target 
                for target in base_urls_roster
            }
            rendering_progress = st.progress(0)
            completed_threads = 0
            total_threads = len(base_urls_roster)
            
            allocated_results_cache = {}
            for localized_thread in concurrent.futures.as_completed(active_threads_map):
                initial_origin_url = active_threads_map[localized_thread]
                try:
                    computed_status, identified_subpage = localized_thread.result()
                    allocated_results_cache[initial_origin_url] = (computed_status, identified_subpage)
                except Exception:
                    allocated_results_cache[initial_origin_url] = ("Offline (Concurrent Fault Access)", initial_origin_url)
                completed_threads += 1
                rendering_progress.progress(completed_threads / total_threads)
        
        # Align result indexing arrays back to layout patterns natively
        for entry in base_urls_roster:
            assigned_status_list.append(allocated_results_cache[entry][0])
            resolved_url_list.append(allocated_results_cache[entry][1])
                
        working_df['Status'] = assigned_status_list
        working_df['Resolved Target URL'] = resolved_url_list
        working_df['Last Scanned Tracking'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        st.session_state.scraped_matrix = working_df
        st.rerun()

if st.sidebar.button("Flush Dashboard Metrics"):
    fresh_reset_df = get_absolute_master_dataset()
    fresh_reset_df['Status'] = "Idle (Standing By)"
    fresh_reset_df['Resolved Target URL'] = fresh_reset_df['Career_Portal']
    fresh_reset_df['Last Scanned Tracking'] = "Never Checked"
    st.session_state.scraped_matrix = fresh_reset_df
    st.rerun()

