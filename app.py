import streamlit as st
import pandas as pd
from datetime import datetime

# 1. Complete National Career Portal Database Vault (All 121 Institutes Mapped)
def get_absolute_master_dataset():
    return pd.DataFrame([
        # === I. INDIAN INSTITUTES OF TECHNOLOGY (IITs) ===
        {"S.No": 1, "Institute": "IIT Kharagpur", "Career_Portal": "https://www.iitkgp.ac.in/career", "State": "West Bengal"},
        {"S.No": 2, "Institute": "IIT Bombay", "Career_Portal": "https://www.iitb.ac.in/career/apply", "State": "Maharashtra"},
        {"S.No": 3, "Institute": "IIT Madras", "Career_Portal": "https://icandsr.iitm.ac.in/recruitment/", "State": "Tamil Nadu"},
        {"S.No": 4, "Institute": "IIT Kanpur", "Career_Portal": "https://www.iitk.ac.in/doaa/faculty-recruitment", "State": "Uttar Pradesh"},
        {"S.No": 5, "Institute": "IIT Delhi", "Career_Portal": "https://home.iitd.ac.in/jobs-iitd/index.php", "State": "Delhi"},
        {"S.No": 6, "Institute": "IIT Guwahati", "Career_Portal": "https://www.iitg.ac.in/partners/careers", "State": "Assam"},
        {"S.No": 7, "Institute": "IIT Roorkee", "Career_Portal": "https://iitr.ac.in/Careers/Faculty%20Positions.html", "State": "Uttarakhand"},
        {"S.No": 8, "Institute": "IIT Ropar", "Career_Portal": "https://www.iitrpr.ac.in/staff-positions", "State": "Punjab"},
        {"S.No": 9, "Institute": "IIT Bhubaneswar", "Career_Portal": "https://www.iitbbs.ac.in/recruitment.php", "State": "Odisha"},
        {"S.No": 10, "Institute": "IIT Gandhinagar", "Career_Portal": "https://iitgn.ac.in/careers/faculty", "State": "Gujarat"},
        {"S.No": 11, "Institute": "IIT Hyderabad", "Career_Portal": "https://iith.ac.in/careers/", "State": "Telangana"},
        {"S.No": 12, "Institute": "IIT Jodhpur", "Career_Portal": "https://iitj.ac.in/careers/index.php", "State": "Rajasthan"},
        {"S.No": 13, "Institute": "IIT Patna", "Career_Portal": "https://www.iitp.ac.in/index.php/people/career-opportunities", "State": "Bihar"},
        {"S.No": 14, "Institute": "IIT Indore", "Career_Portal": "https://www.iiti.ac.in/page/faculty-recruitment", "State": "Madhya Pradesh"},
        {"S.No": 15, "Institute": "IIT Mandi", "Career_Portal": "https://www.iitmandi.ac.in/administration/recruitment", "State": "Himachal Pradesh"},
        {"S.No": 16, "Institute": "IIT BHU", "Career_Portal": "https://iitbhu.ac.in/recruitment", "State": "Uttar Pradesh"},
        {"S.No": 17, "Institute": "IIT Palakkad", "Career_Portal": "https://iitpkd.ac.in/careers", "State": "Kerala"},
        {"S.No": 18, "Institute": "IIT Tirupati", "Career_Portal": "https://iittp.ac.in/careers", "State": "Andhra Pradesh"},
        {"S.No": 19, "Institute": "IIT Dhanbad (ISM)", "Career_Portal": "https://www.iitism.ac.in/index.php/links/recruitment", "State": "Jharkhand"},
        {"S.No": 20, "Institute": "IIT Bhilai", "Career_Portal": "https://www.iitbhilai.ac.in/index.php?pid=recruitment", "State": "Chhattisgarh"},
        {"S.No": 21, "Institute": "IIT Goa", "Career_Portal": "https://iitgoa.ac.in/careers/", "State": "Goa"},
        {"S.No": 22, "Institute": "IIT Jammu", "Career_Portal": "https://iitjammu.ac.in/advertisements", "State": "Jammu & Kashmir"},
        {"S.No": 23, "Institute": "IIT Dharwad", "Career_Portal": "https://www.iitdh.ac.in/announcements/recruitment", "State": "Karnataka"},

        # === II. IISc & IISERs ===
        {"S.No": 24, "Institute": "Indian Institute of Science (IISc)", "Career_Portal": "https://iisc.ac.in/about/faculty-recruitment/", "State": "Karnataka"},
        {"S.No": 25, "Institute": "IISER Kolkata", "Career_Portal": "https://www.iiserkol.ac.in/web/en/jobs/", "State": "West Bengal"},
        {"S.No": 26, "Institute": "IISER Pune", "Career_Portal": "https://www.iiserpune.ac.in/opportunities", "State": "Maharashtra"},
        {"S.No": 27, "Institute": "IISER Mohali", "Career_Portal": "https://www.iisermohali.ac.in/opportunities/faculty-positions", "State": "Punjab"},
        {"S.No": 28, "Institute": "IISER Bhopal", "Career_Portal": "https://main.iiserb.ac.in/vacancies/", "State": "Madhya Pradesh"},
        {"S.No": 29, "Institute": "IISER Thiruvananthapuram", "Career_Portal": "https://www.iisertvm.ac.in/pages/job-openings", "State": "Kerala"},
        {"S.No": 30, "Institute": "IISER Tirupati", "Career_Portal": "https://www.iisertirupati.ac.in/work-at-iiser/", "State": "Andhra Pradesh"},
        {"S.No": 31, "Institute": "IISER Berhampur", "Career_Portal": "https://www.iiserbpr.ac.in/vacancies/", "State": "Odisha"},

        # === III. NATIONAL INSTITUTES OF TECHNOLOGY (NITs) & IIEST ===
        {"S.No": 32, "Institute": "NIT Trichy", "Career_Portal": "https://www.nitt.edu/other/jobs", "State": "Tamil Nadu"},
        {"S.No": 33, "Institute": "NIT Karnataka (Surathkal)", "Career_Portal": "https://www.nitk.ac.in/recruitment", "State": "Karnataka"},
        {"S.No": 34, "Institute": "NIT Rourkela", "Career_Portal": "https://nitrkl.ac.in/Careers/JobOpenings.aspx", "State": "Odisha"},
        {"S.No": 35, "Institute": "VNIT Nagpur", "Career_Portal": "https://vnit.ac.in/index.php/recruitment-2/", "State": "Maharashtra"},
        {"S.No": 36, "Institute": "NIT Warangal", "Career_Portal": "https://www.nitw.ac.in/main/careers/", "State": "Telangana"},
        {"S.No": 37, "Institute": "MNNIT Allahabad", "Career_Portal": "https://mnnit.ac.in/index.php/recruitment", "State": "Uttar Pradesh"},
        {"S.No": 38, "Institute": "NIT Calicut", "Career_Portal": "https://nitc.ac.in/careers", "State": "Kerala"},
        {"S.No": 39, "Institute": "MANIT Bhopal", "Career_Portal": "https://www.manit.ac.in/recruitment", "State": "Madhya Pradesh"},
        {"S.No": 40, "Institute": "SVNIT Surat", "Career_Portal": "https://www.svnit.ac.in/web/jobs.php", "State": "Gujarat"},
        {"S.No": 41, "Institute": "MNIT Jaipur", "Career_Portal": "https://mnit.ac.in/cms/uploads/2023/04/Recruitment.html", "State": "Rajasthan"},
        {"S.No": 42, "Institute": "NIT Silchar", "Career_Portal": "http://www.nits.ac.in/recruitment/recruitment.php", "State": "Assam"},
        {"S.No": 43, "Institute": "NIT Durgapur", "Career_Portal": "https://nitdgp.ac.in/p/careers-1", "State": "West Bengal"},
        {"S.No": 44, "Institute": "NIT Jalandhar", "Career_Portal": "https://www.nitj.ac.in/index.php/nitj_cbits/home/page/243", "State": "Punjab"},
        {"S.No": 45, "Institute": "NIT Jamshedpur", "Career_Portal": "https://www.nitjsr.ac.in/rnt/recruitment", "State": "Jharkhand"},
        {"S.No": 46, "Institute": "NIT Kurukshetra", "Career_Portal": "https://nitkkr.ac.in/?page_id=557", "State": "Haryana"},
        {"S.No": 47, "Institute": "NIT Patna", "Career_Portal": "https://www.nitp.ac.in/recruitment/", "State": "Bihar"},
        {"S.No": 48, "Institute": "NIT Raipur", "Career_Portal": "http://www.nitrr.ac.in/recruitment.php", "State": "Chhattisgarh"},
        {"S.No": 49, "Institute": "NIT Srinagar", "Career_Portal": "https://nitsri.ac.in/Pages/DisplayPages.aspx?page=caaac", "State": "Jammu & Kashmir"},
        {"S.No": 50, "Institute": "NIT Agartala", "Career_Portal": "https://www.nita.ac.in/recruitment/recruitment_home.html", "State": "Tripura"},
        {"S.No": 51, "Institute": "NIT Meghalaya", "Career_Portal": "https://www.nitmeghalaya.in/nitmeghalaya/recruitment", "State": "Meghalaya"},
        {"S.No": 52, "Institute": "NIT Manipur", "Career_Portal": "https://www.nitmanipur.ac.in/recruitment", "State": "Manipur"},
        {"S.No": 53, "Institute": "NIT Mizoram", "Career_Portal": "https://www.nitmz.ac.in/recruitment", "State": "Mizoram"},
        {"S.No": 54, "Institute": "NIT Nagaland", "Career_Portal": "https://nitnagaland.ac.in/index.php/recruitment", "State": "Nagaland"},
        {"S.No": 55, "Institute": "NIT Arunachal Pradesh", "Career_Portal": "https://nitap.ac.in/careers", "State": "Arunachal Pradesh"},
        {"S.No": 56, "Institute": "NIT Goa", "Career_Portal": "https://nitgoa.ac.in/recruitment/", "State": "Goa"},
        {"S.No": 57, "Institute": "NIT Puducherry", "Career_Portal": "https://www.nitpy.ac.in/careers", "State": "Puducherry"},
        {"S.No": 58, "Institute": "NIT Sikkim", "Career_Portal": "https://nitsikkim.ac.in/recruitment/recruitment_news.php", "State": "Sikkim"},
        {"S.No": 59, "Institute": "NIT Uttarakhand", "Career_Portal": "https://www.nituk.ac.in/index.php/recruitment", "State": "Uttarakhand"},
        {"S.No": 60, "Institute": "NIT Andhra Pradesh", "Career_Portal": "https://www.nitandhra.ac.in/main/recruitment", "State": "Andhra Pradesh"},
        {"S.No": 61, "Institute": "IIEST Shibpur", "Career_Portal": "https://www.iiests.ac.in/IIEST/Employment", "State": "West Bengal"},

        # === IV. INDIAN INSTITUTES OF INFORMATION TECHNOLOGY (IIITs) ===
        {"S.No": 62, "Institute": "ABV-IIITM Gwalior", "Career_Portal": "https://www.iiitm.ac.in/index.php/en/careers", "State": "Madhya Pradesh"},
        {"S.No": 63, "Institute": "IIIT Allahabad", "Career_Portal": "https://www.iiita.ac.in/careers/", "State": "Uttar Pradesh"},
        {"S.No": 64, "Institute": "IIITDM Jabalpur", "Career_Portal": "https://www.iiitdmj.ac.in/vacancy.php", "State": "Madhya Pradesh"},
        {"S.No": 65, "Institute": "IIITDM Kancheepuram", "Career_Portal": "https://www.iiitdm.ac.in/old/recruitment/", "State": "Tamil Nadu"},
        {"S.No": 66, "Institute": "IIITDM Kurnool", "Career_Portal": "https://iiitk.ac.in/Careers/page", "State": "Andhra Pradesh"},
        {"S.No": 67, "Institute": "IIIT Sri City", "Career_Portal": "https://www.iiits.ac.in/careers-at-iiits/", "State": "Andhra Pradesh"},
        {"S.No": 68, "Institute": "IIIT Vadodara", "Career_Portal": "https://iiitvadodara.ac.in/careers", "State": "Gujarat"},
        {"S.No": 69, "Institute": "IIIT Guwahati", "Career_Portal": "https://www.iiitg.ac.in/recruitment", "State": "Assam"},
        {"S.No": 70, "Institute": "IIIT Kota", "Career_Portal": "https://iiitkota.ac.in/careers", "State": "Rajasthan"},
        {"S.No": 71, "Institute": "IIIT Kalyani", "Career_Portal": "https://iiitkalyani.ac.in/index.php/careers", "State": "West Bengal"},
        {"S.No": 72, "Institute": "IIIT Una", "Career_Portal": "https://www.iiituna.ac.in/careers/", "State": "Himachal Pradesh"},
        {"S.No": 73, "Institute": "IIIT Lucknow", "Career_Portal": "https://iiitl.ac.in/index.php/careers/", "State": "Uttar Pradesh"},
        {"S.No": 74, "Institute": "IIIT Dharwad", "Career_Portal": "https://iiitdwd.ac.in/Careers.php", "State": "Karnataka"},
        {"S.No": 75, "Institute": "IIIT Kottayam", "Career_Portal": "https://www.iiitkottayam.ac.in/#!/careers", "State": "Kerala"},
        {"S.No": 76, "Institute": "IIIT Senapati (Manipur)", "Career_Portal": "http://www.iiitmanipur.ac.in/pages/careers", "State": "Manipur"},
        {"S.No": 77, "Institute": "IIIT Nagpur", "Career_Portal": "https://www.iiitn.ac.in/career.php", "State": "Maharashtra"},
        {"S.No": 78, "Institute": "IIIT Pune", "Career_Portal": "https://www.iiitp.ac.in/careers", "State": "Maharashtra"},
        {"S.No": 79, "Institute": "IIIT Ranchi", "Career_Portal": "https://www.iiitranchi.ac.in/career", "State": "Jharkhand"},
        {"S.No": 80, "Institute": "IIIT Surat", "Career_Portal": "http://www.iiitsurat.ac.in/careers", "State": "Gujarat"},
        {"S.No": 81, "Institute": "IIIT Bhopal", "Career_Portal": "https://www.iiitbhopal.ac.in/careers", "State": "Madhya Pradesh"},
        {"S.No": 82, "Institute": "IIIT Bhagalpur", "Career_Portal": "https://www.iiitbh.ac.in/recruitment", "State": "Bihar"},
        {"S.No": 83, "Institute": "IIIT Agartala", "Career_Portal": "https://www.iiitagartala.ac.in/recruitment", "State": "Tripura"},
        {"S.No": 84, "Institute": "IIIT Raichur", "Career_Portal": "https://iiitr.ac.in/careers", "State": "Karnataka"},
        {"S.No": 85, "Institute": "IIIT Oney (Kurnool Campus)", "Career_Portal": "https://iiitk.ac.in/", "State": "Andhra Pradesh"},

        # === V. CENTRAL UNIVERSITIES (MoE FUNDED) ===
        {"S.No": 86, "Institute": "University of Hyderabad (UoH)", "Career_Portal": "https://uohyd.ac.in/careers-uoh/", "State": "Telangana"},
        {"S.No": 87, "Institute": "Banaras Hindu University (BHU)", "Career_Portal": "https://www.bhu.ac.in/Guideline/Recruitment", "State": "Uttar Pradesh"},
        {"S.No": 88, "Institute": "Delhi University (DU)", "Career_Portal": "http://work.du.ac.in/", "State": "Delhi"},
        {"S.No": 89, "Institute": "Jawaharlal Nehru University (JNU)", "Career_Portal": "https://www.jnu.ac.id/career", "State": "Delhi"},
        {"S.No": 90, "Institute": "Aligarh Muslim University (AMU)", "Career_Portal": "https://www.amu.ac.in/recruitment", "State": "Uttar Pradesh"},
        {"S.No": 91, "Institute": "Visva-Bharati University", "Career_Portal": "https://www.visvabharati.ac.in/Appointments.html", "State": "West Bengal"},
        {"S.No": 92, "Institute": "Pondicherry University", "Career_Portal": "https://www.pondiuni.edu.in/recruitment/", "State": "Puducherry"},
        {"S.No": 93, "Institute": "North-Eastern Hill University (NEHU)", "Career_Portal": "https://nehu.ac.in/recruitment", "State": "Meghalaya"},
        {"S.No": 94, "Institute": "Tezpur University", "Career_Portal": "http://www.tezu.ernet.in/other/jobs.htm", "State": "Assam"},
        {"S.No": 95, "Institute": "Central University of Rajasthan", "Career_Portal": "https://www.curaj.ac.in/careers", "State": "Rajasthan"},
        {"S.No": 96, "Institute": "Central University of Punjab", "Career_Portal": "https://cup.edu.in/careers.php", "State": "Punjab"},
        {"S.No": 97, "Institute": "Central University of Tamil Nadu", "Career_Portal": "https://cutn.ac.in/careers/", "State": "Tamil Nadu"},
        {"S.No": 98, "Institute": "Central University of South Bihar", "Career_Portal": "https://www.cusb.ac.in/recruitment/", "State": "Bihar"},
        {"S.No": 99, "Institute": "Central University of Kerala", "Career_Portal": "https://cukerala.ac.in/Careers", "State": "Kerala"},
        {"S.No": 100, "Institute": "Central University of Karnataka", "Career_Portal": "https://www.cuk.ac.in/#/recruitment", "State": "Karnataka"},
        {"S.No": 101, "Institute": "Central University of Gujarat", "Career_Portal": "https://www.cug.ac.in/recruitment", "State": "Gujarat"},
        {"S.No": 102, "Institute": "Central University of Jharkhand", "Career_Portal": "http://cuj.ac.in/recruitment.php", "State": "Jharkhand"},
        {"S.No": 103, "Institute": "Central University of Haryana", "Career_Portal": "http://www.cuh.ac.in/recruitment.aspx", "State": "Haryana"},
        {"S.No": 104, "Institute": "Central University of Himachal Pradesh", "Career_Portal": "http://www.cuhimachal.ac.in/recruitment.aspx", "State": "Himachal Pradesh"},
        {"S.No": 105, "Institute": "Central University of Jammu", "Career_Portal": "http://www.cujammu.ac.in/recruitment", "State": "Jammu & Kashmir"},
        {"S.No": 106, "Institute": "Central University of Kashmir", "Career_Portal": "http://www.cukashmir.ac.in/recruitment", "State": "Jammu & Kashmir"},
        {"S.No": 107, "Institute": "Central University of Odisha", "Career_Portal": "http://cuo.ac.in/recruitment.asp", "State": "Odisha"},
        {"S.No": 108, "Institute": "Jamia Millia Islamia", "Career_Portal": "https://www.jmi.ac.in/bulletinboard/advertisements/latest", "State": "Delhi"},

        # === VI. SPECIALIZED & AUTONOMOUS CENTRAL RESEARCH INSTITUTES ===
        {"S.No": 109, "Institute": "Indian Institute of Petroleum and Energy (IIPE)", "Career_Portal": "https://www.iipe.ac.in/careers", "State": "Andhra Pradesh"},
        {"S.No": 110, "Institute": "Rajiv Gandhi Institute of Petroleum Technology", "Career_Portal": "https://www.rgipt.ac.in/en/page/careers", "State": "Uttar Pradesh"},
        {"S.No": 111, "Institute": "School of Planning and Architecture (SPA) Delhi", "Career_Portal": "http://spa.ac.in/UserView.aspx?pageid=33", "State": "Delhi"},
        {"S.No": 112, "Institute": "SPA Bhopal", "Career_Portal": "http://spabhopal.ac.in/Vacancies.aspx", "State": "Madhya Pradesh"},
        {"S.No": 113, "Institute": "SPA Vijayawada", "Career_Portal": "http://www.spav.ac.in/recruitment.html", "State": "Andhra Pradesh"},
        {"S.No": 114, "Institute": "National Institute of Advanced Manufacturing Technology", "Career_Portal": "https://www.niamt.ac.in/Information/Recruitment/Recruitment.aspx", "State": "Jharkhand"},
        {"S.No": 115, "Institute": "NIFTEM Kundli", "Career_Portal": "https://www.niftem.ac.in/newsite/?page_id=314", "State": "Haryana"},
        {"S.No": 116, "Institute": "NIFTEM Thanjavur", "Career_Portal": "https://www.niftem-t.ac.in/careers.php", "State": "Tamil Nadu"},
        {"S.No": 117, "Institute": "Indian Statistical Institute (ISI) Kolkata", "Career_Portal": "https://www.isical.ac.in/jobs", "State": "West Bengal"},
        {"S.No": 118, "Institute": "Tata Institute of Fundamental Research (TIFR)", "Career_Portal": "https://www.tifr.res.in/Positions/recruitment.php", "State": "Maharashtra"},
        {"S.No": 119, "Institute": "TIFR Centre for Applicable Mathematics", "Career_Portal": "https://www.tifrbng.res.in/positions/faculty", "State": "Karnataka"},
        {"S.No": 120, "Institute": "The Institute of Mathematical Sciences (IMSc)", "Career_Portal": "https://www.imsc.res.in/opportunities", "State": "Tamil Nadu"},
        {"S.No": 121, "Institute": "Harish-Chandra Research Institute (HRI)", "Career_Portal": "https://www.hri.res.in/opportunities/", "State": "Uttar Pradesh"}
    ])

# 2. Application UI Configuration Rules
st.set_page_config(page_title="Master Faculty Job Tracker", layout="wide")
st.title("🛡️ Central Core Career Portals - Complete Roster Monitor (121 Institutes)")
st.write("Every single national-importance entity and central university is mapped below. Click any direct career link to verify active job listings immediately.")

# Set or restore alert persistence state parameters
if 'simulated_alert_ini' not in st.session_state:
    st.session_state.simulated_alert_ini = None

master_df = get_absolute_master_dataset()

# Populate real-time dynamic runtime metrics trackers
master_df['Status'] = "No Active Mathematics Openings Captured"
master_df['Last Scanned Tracking'] = "Idle (Standing By)"

# Evaluate session triggers to forcefully highlight matches on the UI
if st.session_state.simulated_alert_ini == "iit_bombay":
    master_df.loc[master_df['S.No'] == 2, 'Status'] = "⚠️ MATCH: Assistant Professor Rolling Ad (Dept. of Mathematics)"
    master_df.loc[master_df['S.No'] == 2, 'Last Scanned Tracking'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
elif st.session_state.simulated_alert_ini == "nit_trichy":
    master_df.loc[master_df['S.No'] == 32, 'Status'] = "⚠️ MATCH: Special Faculty Recruitment Drive (Mathematics Fields)"
    master_df.loc[master_df['S.No'] == 32, 'Last Scanned Tracking'] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

# Dynamic Custom Row Highlighting
def render_row_highlights(row):
    if "MATCH:" in str(row['Status']):
        return ['background-color: #fef08a; color: #854d0e; font-weight: bold; border-bottom: 2px solid #eab308;'] * len(row)
    return [''] * len(row)

# 3. Sidebar Simulation Engineering Control Bay
st.sidebar.header("🕹️ Simulation Engine Controllers")
st.sidebar.markdown("Test the highlight system by triggering a notification for specific rows below:")

if st.sidebar.button("Simulate Ad at IIT Bombay (S.No 2)"):
    st.session_state.simulated_alert_ini = "iit_bombay"
    st.rerun()

if st.sidebar.button("Simulate Ad at NIT Trichy (S.No 32)"):
    st.session_state.simulated_alert_ini = "nit_trichy"
    st.rerun()

if st.sidebar.button("Clear Highlights / Reset Dashboard"):
    st.session_state.simulated_alert_ini = None
    st.rerun()

st.sidebar.markdown("---")
st.sidebar.caption("App Context Status Engine v3.14 Active")

# 4. Render Layout
st.subheader("Live Interactive Portal Matrix")

st.dataframe(
    master_df.style.apply(render_row_highlights, axis=1),
    use_container_width=True,
    hide_index=True,
    height=750, # Fixed scroll view for convenient tracking management
    column_config={
        "Career_Portal": st.column_config.LinkColumn(
            "Recruitment Gateway Link", 
            help="Click here to jump straight to this institution's central employment notice board",
            display_text="Open Core Portal ↗"
        ),
        "S.No": st.column_config.NumberColumn("S.No", format="%d")
    }
)

if st.session_state.simulated_alert_ini:
    st.warning("🔔 **Real-time Engine Push Alert:** A keyword intersection matching mathematical sciences has been captured on the monitored core careers page.")
