"""
National Faculty Career Portal Monitor
======================================
Monitors 121 premium Indian institutes (IITs, NITs, IISERs, IIITs,
Central Universities) for live faculty recruitment activity.

Architecture
------------
1. Dynamic two-step discovery pipeline (sub-path probe -> root fallback)
2. Secure ETL keyword / regex extraction (no PDF-subject filtering)
3. HTTP-error shielding (no keyword scans on error pages)
4. Streamlit wide-layout UI with multi-row selection, dual link columns,
   conditional row coloring, ThreadPoolExecutor (15 workers), and full
   session-state preservation.

Run:  streamlit run faculty_portal_monitor.py
"""

import re
import time
import datetime as dt
from concurrent.futures import ThreadPoolExecutor, as_completed

import pandas as pd
import requests
import streamlit as st
import urllib3
from bs4 import BeautifulSoup

# ---------------------------------------------------------------------------
# 3. ERROR & FALSE-POSITIVE SHIELDING  -> suppress insecure-connection noise
# ---------------------------------------------------------------------------
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# ---------------------------------------------------------------------------
# INSTITUTE ROSTER  (121 institutes: 23 IIT + 31 NIT + 7 IISER + 26 IIIT
#                    + 34 Central Universities)
# ---------------------------------------------------------------------------
INSTITUTES = {
    # ---------------------------- IITs (23) ------------------------------
    "IIT Bombay":        "https://www.iitb.ac.in",
    "IIT Delhi":         "https://home.iitd.ac.in",
    "IIT Madras":        "https://www.iitm.ac.in",
    "IIT Kanpur":        "https://www.iitk.ac.in",
    "IIT Kharagpur":     "https://www.iitkgp.ac.in",
    "IIT Roorkee":       "https://www.iitr.ac.in",
    "IIT Guwahati":      "https://www.iitg.ac.in",
    "IIT Hyderabad":     "https://www.iith.ac.in",
    "IIT Indore":        "https://www.iiti.ac.in",
    "IIT (BHU) Varanasi": "https://www.iitbhu.ac.in",
    "IIT Gandhinagar":   "https://www.iitgn.ac.in",
    "IIT Patna":         "https://www.iitp.ac.in",
    "IIT Ropar":         "https://www.iitrpr.ac.in",
    "IIT Bhubaneswar":   "https://www.iitbbs.ac.in",
    "IIT Jodhpur":       "https://www.iitj.ac.in",
    "IIT Mandi":         "https://www.iitmandi.ac.in",
    "IIT (ISM) Dhanbad": "https://www.iitism.ac.in",
    "IIT Palakkad":      "https://www.iitpkd.ac.in",
    "IIT Tirupati":      "https://www.iittp.ac.in",
    "IIT Bhilai":        "https://www.iitbhilai.ac.in",
    "IIT Goa":           "https://www.iitgoa.ac.in",
    "IIT Jammu":         "https://www.iitjammu.ac.in",
    "IIT Dharwad":       "https://www.iitdh.ac.in",
    # ---------------------------- NITs (31) ------------------------------
    "NIT Trichy":        "https://www.nitt.edu",
    "NIT Surathkal":     "https://www.nitk.ac.in",
    "NIT Warangal":      "https://www.nitw.ac.in",
    "NIT Rourkela":      "https://www.nitrkl.ac.in",
    "NIT Calicut":       "https://www.nitc.ac.in",
    "MNNIT Allahabad":   "https://www.mnnit.ac.in",
    "MANIT Bhopal":      "https://www.manit.ac.in",
    "VNIT Nagpur":       "https://vnit.ac.in",
    "MNIT Jaipur":       "https://www.mnit.ac.in",
    "NIT Kurukshetra":   "https://www.nitkkr.ac.in",
    "NIT Durgapur":      "https://www.nitdgp.ac.in",
    "NIT Silchar":       "https://www.nits.ac.in",
    "NIT Hamirpur":      "https://www.nith.ac.in",
    "NIT Jalandhar":     "https://www.nitj.ac.in",
    "NIT Patna":         "https://www.nitp.ac.in",
    "NIT Raipur":        "https://www.nitrr.ac.in",
    "NIT Srinagar":      "https://www.nitsri.ac.in",
    "NIT Agartala":      "https://www.nita.ac.in",
    "NIT Arunachal Pradesh": "https://www.nitap.ac.in",
    "NIT Delhi":         "https://www.nitdelhi.ac.in",
    "NIT Goa":           "https://www.nitgoa.ac.in",
    "NIT Manipur":       "https://www.nitmanipur.ac.in",
    "NIT Meghalaya":     "https://www.nitm.ac.in",
    "NIT Mizoram":       "https://www.nitmz.ac.in",
    "NIT Nagaland":      "https://www.nitnagaland.ac.in",
    "NIT Puducherry":    "https://nitpy.ac.in",
    "NIT Sikkim":        "https://www.nitsikkim.ac.in",
    "NIT Uttarakhand":   "https://www.nituk.ac.in",
    "NIT Andhra Pradesh": "https://www.nitandhra.ac.in",
    "NIT Jamshedpur":    "https://www.nitjsr.ac.in",
    "SVNIT Surat":       "https://www.svnit.ac.in",
    # --------------------------- IISERs (7) ------------------------------
    "IISER Pune":            "https://www.iiserpune.ac.in",
    "IISER Kolkata":         "https://www.iiserkol.ac.in",
    "IISER Mohali":          "https://www.iisermohali.ac.in",
    "IISER Bhopal":          "https://www.iiserb.ac.in",
    "IISER Thiruvananthapuram": "https://www.iisertvm.ac.in",
    "IISER Tirupati":        "https://www.iisertirupati.ac.in",
    "IISER Berhampur":       "https://www.iiserbpr.ac.in",
    # ---------------------------- IIITs (26) -----------------------------
    "IIIT Allahabad":        "https://www.iiita.ac.in",
    "ABV-IIITM Gwalior":     "https://www.iiitm.ac.in",
    "IIITDM Jabalpur":       "https://www.iiitdmj.ac.in",
    "IIITDM Kancheepuram":   "https://www.iiitdm.ac.in",
    "IIIT Hyderabad":        "https://www.iiit.ac.in",
    "IIIT Delhi":            "https://www.iiitd.ac.in",
    "IIIT Bangalore":        "https://www.iiitb.ac.in",
    "IIIT Sri City":         "https://www.iiits.ac.in",
    "IIIT Guwahati":         "https://www.iiitg.ac.in",
    "IIIT Vadodara":         "https://iiitvadodara.ac.in",
    "IIIT Kota":             "https://iiitkota.ac.in",
    "IIIT Tiruchirappalli":  "https://www.iiitt.ac.in",
    "IIIT Una":              "https://iiitu.ac.in",
    "IIIT Sonepat":          "https://www.iiitsonepat.ac.in",
    "IIIT Kalyani":          "https://www.iiitkalyani.ac.in",
    "IIIT Lucknow":          "https://iiitl.ac.in",
    "IIIT Dharwad":          "https://iiitdwd.ac.in",
    "IIITDM Kurnool":        "https://www.iiitk.ac.in",
    "IIIT Kottayam":         "https://www.iiitkottayam.ac.in",
    "IIIT Manipur":          "https://www.iiitmanipur.ac.in",
    "IIIT Nagpur":           "https://www.iiitn.ac.in",
    "IIIT Pune":             "https://www.iiitp.ac.in",
    "IIIT Ranchi":           "https://iiitranchi.ac.in",
    "IIIT Surat":            "https://www.iiitsurat.ac.in",
    "IIIT Bhopal":           "https://iiitbhopal.ac.in",
    "IIIT Bhagalpur":        "https://www.iiitbh.ac.in",
    # --------------------- Central Universities (34) ---------------------
    "University of Delhi":           "https://www.du.ac.in",
    "Jawaharlal Nehru University":   "https://www.jnu.ac.in",
    "Banaras Hindu University":      "https://www.bhu.ac.in",
    "Aligarh Muslim University":     "https://www.amu.ac.in",
    "Jamia Millia Islamia":          "https://www.jmi.ac.in",
    "University of Hyderabad":       "https://uohyd.ac.in",
    "Pondicherry University":        "https://www.pondiuni.edu.in",
    "Tezpur University":             "https://www.tezu.ernet.in",
    "NEHU Shillong":                 "https://www.nehu.ac.in",
    "Assam University":              "https://www.aus.ac.in",
    "Nagaland University":           "https://nagalanduniversity.ac.in",
    "Manipur University":            "https://www.manipuruniv.ac.in",
    "Mizoram University":            "https://www.mzu.edu.in",
    "Tripura University":            "https://www.tripurauniv.ac.in",
    "Rajiv Gandhi University":       "https://www.rgu.ac.in",
    "Sikkim University":             "https://cus.ac.in",
    "Visva-Bharati":                 "https://www.visvabharati.ac.in",
    "University of Allahabad":       "https://www.allduniv.ac.in",
    "BBAU Lucknow":                  "https://www.bbau.ac.in",
    "Central University of Punjab":  "https://www.cup.edu.in",
    "Central University of Haryana": "https://www.cuh.ac.in",
    "Central University of Rajasthan": "https://www.curaj.ac.in",
    "Central University of Gujarat": "https://www.cug.ac.in",
    "Central University of Kerala":  "https://www.cukerala.ac.in",
    "Central University of Karnataka": "https://www.cuk.ac.in",
    "Central University of Tamil Nadu": "https://cutn.ac.in",
    "Central University of Jharkhand": "https://cuj.ac.in",
    "University of Kashmir":         "https://www.kashmiruniversity.net",
    "Central University of Jammu":   "https://www.cujammu.ac.in",
    "Central University of Himachal Pradesh": "https://www.cuhimachal.ac.in",
    "Central University of South Bihar": "https://www.cusb.ac.in",
    "Central University of Odisha":  "https://cuo.ac.in",
    "IGNOU New Delhi":               "https://www.ignou.ac.in",
    "EFLU Hyderabad":                "https://www.efluniversity.ac.in",
}

# ---------------------------------------------------------------------------
# 1. DYNAMIC TWO-STEP DISCOVERY PIPELINE
# ---------------------------------------------------------------------------
SUB_PATHS = [
    "/careers", "/career", "/recruitment", "/recruitments",
    "/jobs", "/job", "/vacancies", "/vacancy",
    "/faculty-recruitment", "/positions", "/jobs-at", "/advertisement",
]
PROBE_TIMEOUT = 4   # Step A — lightweight sub-path probe
ROOT_TIMEOUT  = 6   # Step B — secure root homepage fallback

HEADERS = {
    "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                   "AppleWebKit/537.36 (KHTML, like Gecko) "
                   "Chrome/124.0 Safari/537.36"),
    "Accept-Language": "en-IN,en;q=0.9",
}

# ---------------------------------------------------------------------------
# 2. SECURE ETL CRITERIA — structural recruitment anchors (NOT subjects,
#    because actual subject lists live inside the linked PDFs)
# ---------------------------------------------------------------------------
STRUCTURAL_ANCHORS = [
    "faculty recruitment", "faculty positions", "faculty position",
    "assistant professor", "associate professor", "professor recruitment",
    "advt no", "advt. no", "advertisement no", "advertisement number",
    "rolling advertisement", "rolling advt", "faculty vacancy",
    "recruitment of faculty", "applications are invited", "special recruitment",
]
ROLLING_ANCHORS = [
    "rolling advertisement", "rolling advt", "rolling basis",
    "throughout the year", "open throughout", "year-round",
    "applications accepted continuously", "no last date",
]

# Strict regex: Advertisement number sequences  (e.g. "Advt. No: IITD/Estt/05/2026")
ADVT_REGEX = re.compile(
    r"(?:advt|advertisement|advert)\.?\s*(?:no|number|num)?\.?\s*[:#\-]?\s*"
    r"((?=[a-z0-9/\-\.\(\)_]{0,40}\d)"          # captured token MUST contain a digit
    r"[a-z0-9][a-z0-9/\-\.\(\)_]{2,40}[a-z0-9\)])",
    re.IGNORECASE,
)

# Alphanumeric date matching: 12/06/2026, 12-06-26, 12 june 2026, june 12, 2026
DATE_REGEX = re.compile(
    r"(\b\d{1,2}[\/\-\.]\d{1,2}[\/\-\.]\d{2,4}\b"
    r"|\b\d{1,2}(?:st|nd|rd|th)?\s+(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|"
    r"apr(?:il)?|may|jun(?:e)?|jul(?:y)?|aug(?:ust)?|sep(?:t|tember)?|"
    r"oct(?:ober)?|nov(?:ember)?|dec(?:ember)?)[\s,]+\d{4}\b"
    r"|\b(?:jan(?:uary)?|feb(?:ruary)?|mar(?:ch)?|apr(?:il)?|may|jun(?:e)?|"
    r"jul(?:y)?|aug(?:ust)?|sep(?:t|tember)?|oct(?:ober)?|nov(?:ember)?|"
    r"dec(?:ember)?)\s+\d{1,2},?\s+\d{4}\b)",
    re.IGNORECASE,
)


def _safe_request(session: requests.Session, url: str, timeout: int,
                  method: str = "GET") -> requests.Response | None:
    """Single guarded HTTP call. Returns None on any transport failure."""
    try:
        if method == "HEAD":
            resp = session.head(url, timeout=timeout, verify=False,
                                allow_redirects=True, headers=HEADERS)
        else:
            resp = session.get(url, timeout=timeout, verify=False,
                               allow_redirects=True, headers=HEADERS)
        return resp
    except requests.RequestException:
        return None


def discover_career_url(session: requests.Session, root: str) -> tuple[str, requests.Response | None, str]:
    """
    Step A: probe common structured sub-paths (HEAD first, GET to fetch body)
            with a short 4-second timeout. Lock onto the first HTTP 200.
    Step B: if every sub-path fails (404 / 403 / timeout), fall back to the
            secure root homepage with a 6-second timeout.
    Returns (scraped_url, response_or_None, pipeline_step_label).
    """
    root = root.rstrip("/")
    for path in SUB_PATHS:
        candidate = root + path
        head = _safe_request(session, candidate, PROBE_TIMEOUT, method="HEAD")
        if head is not None and head.status_code == 200:
            # Lock on: pull the body with a lightweight GET
            body = _safe_request(session, candidate, PROBE_TIMEOUT, method="GET")
            if body is not None and body.status_code == 200:
                return candidate, body, "Step A (Sub-path)"
        # Some servers reject HEAD (405/403) yet serve GET — one retry
        elif head is not None and head.status_code in (403, 405):
            body = _safe_request(session, candidate, PROBE_TIMEOUT, method="GET")
            if body is not None and body.status_code == 200:
                return candidate, body, "Step A (Sub-path)"

    # Step B — root homepage fallback
    body = _safe_request(session, root, ROOT_TIMEOUT, method="GET")
    return root, body, "Step B (Root Fallback)"


def extract_signals(html: str) -> dict:
    """ETL: BeautifulSoup text isolation -> collapse whitespace -> lowercase
    -> structural anchor scan -> strict regex isolation of Advt numbers and
    publication / deadline dates -> Rolling vs Term categorisation."""
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()
    raw = soup.get_text(separator=" ")
    text = re.sub(r"\s+", " ", raw).strip().lower()      # discard whitespace, force lowercase

    hits = [kw for kw in STRUCTURAL_ANCHORS if kw in text]
    if not hits:
        return {"active": False, "hits": [], "advts": [], "dates": [], "rolling": False}

    advts = list(dict.fromkeys(m.strip(" .") for m in ADVT_REGEX.findall(text)))[:4]
    dates = list(dict.fromkeys(DATE_REGEX.findall(text)))[:4]
    rolling = any(kw in text for kw in ROLLING_ANCHORS)
    return {"active": True, "hits": hits[:5], "advts": advts,
            "dates": dates, "rolling": rolling}


def scan_institute(name: str, root: str) -> dict:
    """Full pipeline for one institute. Thread-safe (own Session)."""
    started = time.perf_counter()
    session = requests.Session()
    row = {
        "Institute": name,
        "Input Root Base URL": root,
        "Actual Scraped URL Link": root,
        "Pipeline": "—",
        "Status": "⚪ Offline (Unreachable)",
        "Category": "—",
        "Advt Numbers": "—",
        "Dates Detected": "—",
        "Anchors Matched": "—",
        "Latency (s)": 0.0,
        "Scanned At": dt.datetime.now().strftime("%H:%M:%S"),
        "_state": "offline",
    }
    try:
        scraped_url, resp, step = discover_career_url(session, root)
        row["Actual Scraped URL Link"] = scraped_url
        row["Pipeline"] = step

        if resp is None:
            row["Status"] = "⚪ Offline (Timeout / DNS)"
            return row

        # --- 3. SHIELDING: never keyword-scan custom error pages -----------
        if resp.status_code >= 400:
            row["Status"] = f"⚪ Offline (HTTP Error {resp.status_code})"
            return row

        signals = extract_signals(resp.text)
        if not signals["active"]:
            row["Status"] = "⬜ Online — No Recruitment Anchors"
            row["_state"] = "quiet"
            return row

        row["Status"] = "🟢 Active Recruitment Detected"
        row["Category"] = "🔄 Rolling Ad" if signals["rolling"] else "📅 Term Call"
        row["_state"] = "rolling" if signals["rolling"] else "term"
        row["Advt Numbers"] = " | ".join(signals["advts"]) or "—"
        row["Dates Detected"] = " | ".join(signals["dates"]) or "—"
        row["Anchors Matched"] = ", ".join(signals["hits"])
        return row
    except Exception as exc:  # absolute last-resort guard per thread
        row["Status"] = f"⚪ Offline (Engine Error: {type(exc).__name__})"
        return row
    finally:
        row["Latency (s)"] = round(time.perf_counter() - started, 2)
        session.close()


# ---------------------------------------------------------------------------
# CONCURRENT EXECUTION — ThreadPoolExecutor, 15 max workers
# ---------------------------------------------------------------------------
def run_concurrent_scan(targets: dict[str, str]) -> None:
    progress = st.progress(0.0, text="Initialising thread pool (15 workers)…")
    total, done = len(targets), 0
    with ThreadPoolExecutor(max_workers=15) as pool:
        futures = {pool.submit(scan_institute, n, u): n for n, u in targets.items()}
        for fut in as_completed(futures):
            result = fut.result()
            st.session_state.results[result["Institute"]] = result
            done += 1
            progress.progress(done / total,
                              text=f"Scanned {done}/{total} — {result['Institute']}")
    progress.empty()
    st.session_state.last_scan = dt.datetime.now().strftime("%d %b %Y, %H:%M:%S")


# ---------------------------------------------------------------------------
# 4. STREAMLIT UI ARCHITECTURE
# ---------------------------------------------------------------------------
st.set_page_config(page_title="National Faculty Career Portal Monitor",
                   page_icon="🎓", layout="wide")

# ----- Session-state bootstrap (fully preserved across reruns) -------------
if "results" not in st.session_state:
    st.session_state.results = {}        # {institute: row dict}
if "last_scan" not in st.session_state:
    st.session_state.last_scan = None

st.title("🎓 National Faculty Career Portal Monitor")
st.caption(f"121 premium institutes • Two-step discovery pipeline • "
           f"ThreadPool (15 workers) • Last scan: "
           f"{st.session_state.last_scan or 'never'}")

# ----- Sidebar Deck ---------------------------------------------------------
with st.sidebar:
    st.header("🛰️ Mission Control Deck")

    st.subheader("Targeted Multi-Row Scan")
    chosen = st.multiselect("Pick institutes to probe",
                            options=sorted(INSTITUTES.keys()),
                            placeholder="Select one or more…")
    if st.button("🎯 Scan Selected Targets", use_container_width=True,
                 disabled=not chosen):
        run_concurrent_scan({n: INSTITUTES[n] for n in chosen})
        st.rerun()

    st.divider()
    st.subheader("Global Controller")
    if st.button("🌐 Execute Global Roster Scan", type="primary",
                 use_container_width=True):
        run_concurrent_scan(INSTITUTES)
        st.rerun()

    st.divider()
    if st.button("🧹 Clear Session Results", use_container_width=True):
        st.session_state.results = {}
        st.session_state.last_scan = None
        st.rerun()

    st.divider()
    st.markdown(
        "**Legend**\n\n"
        "🟩 Soft emerald — active **rolling** advertisement\n\n"
        "🟨 Soft amber — standard **term** call\n\n"
        "⬜ Muted gray — offline / broken / quiet domain"
    )

# ----- Build the master dataframe (scanned + pending rows) ------------------
rows = []
for name, root in INSTITUTES.items():
    if name in st.session_state.results:
        rows.append(st.session_state.results[name])
    else:
        rows.append({
            "Institute": name, "Input Root Base URL": root,
            "Actual Scraped URL Link": root, "Pipeline": "—",
            "Status": "⏳ Not Scanned Yet", "Category": "—",
            "Advt Numbers": "—", "Dates Detected": "—",
            "Anchors Matched": "—", "Latency (s)": 0.0,
            "Scanned At": "—", "_state": "pending",
        })

df = pd.DataFrame(rows)

# ----- KPI strip -------------------------------------------------------------
k1, k2, k3, k4 = st.columns(4)
k1.metric("Roster Size", len(df))
k2.metric("🔄 Rolling Ads", int((df["_state"] == "rolling").sum()))
k3.metric("📅 Term Calls", int((df["_state"] == "term").sum()))
k4.metric("⚪ Offline / Broken", int((df["_state"] == "offline").sum()))

# ----- Conditional row coloring ----------------------------------------------
ROW_STYLES = {
    "rolling": "background-color: #d1f5e0; color: #14532d;",   # soft emerald
    "term":    "background-color: #fdf0c2; color: #713f12;",   # soft amber
    "offline": "background-color: #ececec; color: #6b7280;",   # muted gray
    "quiet":   "",
    "pending": "",
}

def style_rows(row: pd.Series) -> list[str]:
    return [ROW_STYLES.get(row["_state"], "")] * len(row)

display_cols = ["Institute", "Status", "Category", "Advt Numbers",
                "Dates Detected", "Anchors Matched", "Pipeline",
                "Input Root Base URL", "Actual Scraped URL Link",
                "Latency (s)", "Scanned At", "_state"]
styled = (df[display_cols]
          .style.apply(style_rows, axis=1)
          .hide(["_state"], axis="columns"))

# ----- Multi-row selectable interactive dataframe ----------------------------
st.subheader("📋 Live Roster Workspace")
event = st.dataframe(
    styled,
    use_container_width=True,
    height=620,
    hide_index=True,
    on_select="rerun",
    selection_mode="multi-row",
    column_config={
        "Input Root Base URL": st.column_config.LinkColumn(
            "Input Root Base URL", help="Original homepage supplied to the engine"),
        "Actual Scraped URL Link": st.column_config.LinkColumn(
            "Actual Scraped URL Link",
            help="Sub-page discovered by the two-step pipeline — verify the source"),
        "Latency (s)": st.column_config.NumberColumn(format="%.2f"),
    },
)

# ----- Act on the dataframe selection ----------------------------------------
selected_idx = event.selection.rows if event and event.selection else []
selected_names = df.iloc[selected_idx]["Institute"].tolist() if selected_idx else []

c1, c2 = st.columns([1, 3])
with c1:
    if st.button(f"🔁 Re-Scan {len(selected_names)} Highlighted Row(s)",
                 disabled=not selected_names, use_container_width=True):
        run_concurrent_scan({n: INSTITUTES[n] for n in selected_names})
        st.rerun()
with c2:
    if selected_names:
        st.info("Selected: " + ", ".join(selected_names))

# ----- Export ----------------------------------------------------------------
st.download_button(
    "⬇️ Download Current Snapshot (CSV)",
    df.drop(columns=["_state"]).to_csv(index=False).encode("utf-8"),
    file_name="faculty_portal_snapshot.csv",
    mime="text/csv",
)
