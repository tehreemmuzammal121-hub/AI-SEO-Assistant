import csv
import html
import io
import time
import streamlit as st
from seo_engine import (
    audit_on_page_content,
    generate_off_page_strategy,
    generate_seo_strategy,
    generate_technical_seo_plan,
)

st.set_page_config(
    page_title="AI SEO Assistant",
    layout="wide",
)

st.markdown(
    """
    <style>
        .stApp {
            background-color: #ffffff;
            color: #14532d;
        }
        header[data-testid="stHeader"] {
            background-color: #ffffff;
            border-bottom: 1px solid #bbf7d0;
        }
        section[data-testid="stSidebar"] {
            background-color: #f0fdf4;
            border-right: 1.5px solid #86efac;
        }
        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] span,
        section[data-testid="stSidebar"] label {
            color: #14532d !important;
        }
        .sidebar-brand {
            background-color: #15803d;
            color: #ffffff !important;
            padding: 14px 16px;
            border-radius: 10px;
            margin-bottom: 16px;
            border: 1px solid #14532d;
        }
        .sidebar-brand-title {
            color: #ffffff !important;
            font-size: 16px;
            font-weight: 700;
            margin: 0 0 2px 0;
        }
        .sidebar-brand-sub {
            color: #dcfce7 !important;
            font-size: 12px;
            margin: 0;
        }
        section[data-testid="stSidebar"] .stButton > button {
            width: 100%;
            text-align: left !important;
            justify-content: flex-start !important;
            border-radius: 8px !important;
            font-weight: 600 !important;
            padding: 10px 14px !important;
            margin-bottom: 4px !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="secondary"] {
            background-color: #ffffff !important;
            color: #15803d !important;
            border: 1.5px solid #86efac !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="secondary"]:hover {
            background-color: #dcfce7 !important;
            border-color: #15803d !important;
            color: #14532d !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] {
            background-color: #15803d !important;
            color: #ffffff !important;
            border: 1.5px solid #14532d !important;
        }
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] p,
        section[data-testid="stSidebar"] .stButton > button[kind="primary"] span {
            color: #ffffff !important;
        }
        .seo-hero {
            background: linear-gradient(135deg, #14532d 0%, #15803d 100%);
            color: #ffffff;
            padding: 24px 28px;
            border-radius: 12px;
            margin-bottom: 20px;
            border: 1.5px solid #14532d;
        }
        .seo-hero-badge {
            display: inline-block;
            background-color: rgba(255, 255, 255, 0.16);
            color: #ecfdf5;
            font-size: 11px;
            font-weight: 700;
            letter-spacing: 0.6px;
            padding: 4px 10px;
            border-radius: 999px;
            margin-bottom: 8px;
            text-transform: uppercase;
        }
        .seo-hero h1 {
            color: #ffffff !important;
            font-size: 28px;
            font-weight: 700;
            margin: 0 0 6px 0;
        }
        .seo-hero p {
            color: #dcfce7 !important;
            font-size: 14px;
            margin: 0;
        }
        .seo-card {
            background-color: #ffffff;
            border: 1.5px solid #22c55e;
            border-left: 5px solid #15803d;
            border-radius: 10px;
            padding: 16px 18px;
            margin-bottom: 16px;
        }
        .seo-card-title {
            color: #15803d;
            font-size: 16px;
            font-weight: 700;
            margin-bottom: 6px;
        }
        .seo-card-body {
            color: #1f2937;
            font-size: 14px;
            line-height: 1.55;
            margin: 0;
        }
        .seo-card ul {
            margin: 6px 0 0 0;
            padding-left: 18px;
            color: #1f2937;
        }
        .seo-card li {
            margin-bottom: 6px;
            font-size: 14px;
            line-height: 1.45;
        }
        [data-testid="stWidgetLabel"],
        [data-testid="stWidgetLabel"] *,
        .stTextInput label,
        .stTextInput label *,
        .stSelectbox label,
        .stSelectbox label *,
        .stTextArea label,
        .stTextArea label * {
            color: #15803d !important;
            font-weight: 700 !important;
            opacity: 1 !important;
        }
        div[data-baseweb="input"] > div,
        div[data-baseweb="textarea"] > div,
        div[data-baseweb="select"] > div {
            background-color: #ffffff !important;
            color: #111827 !important;
            border: 1.5px solid #16a34a !important;
            border-radius: 8px !important;
        }
        div[data-baseweb="input"] input,
        div[data-baseweb="textarea"] textarea,
        div[data-baseweb="select"] span,
        div[data-baseweb="select"] div {
            background-color: #ffffff !important;
            color: #111827 !important;
            -webkit-text-fill-color: #111827 !important;
        }
        div[data-baseweb="input"] input::placeholder,
        div[data-baseweb="textarea"] textarea::placeholder {
            color: #6b7280 !important;
            -webkit-text-fill-color: #6b7280 !important;
            opacity: 1 !important;
        }
        ul[role="listbox"] {
            background-color: #ffffff !important;
            border: 1.5px solid #16a34a !important;
        }
        ul[role="listbox"] li {
            background-color: #ffffff !important;
            color: #111827 !important;
        }
        ul[role="listbox"] li:hover {
            background-color: #f0fdf4 !important;
            color: #15803d !important;
        }
        .main .stButton > button,
        .main .stButton > button[kind="primary"],
        .main .stButton > button[data-testid="stBaseButton-primary"],
        .stDownloadButton > button,
        .stDownloadButton > button[data-testid="stBaseButton-secondary"] {
            background-color: #15803d !important;
            background: #15803d !important;
            color: #ffffff !important;
            border: 1.5px solid #14532d !important;
            border-radius: 8px !important;
            font-weight: 600 !important;
            padding: 8px 20px !important;
        }
        .main .stButton > button *,
        .stDownloadButton > button * {
            color: #ffffff !important;
            -webkit-text-fill-color: #ffffff !important;
        }
        .main .stButton > button:hover,
        .main .stButton > button[kind="primary"]:hover,
        .main .stButton > button[data-testid="stBaseButton-primary"]:hover,
        .stDownloadButton > button:hover {
            background-color: #166534 !important;
            background: #166534 !important;
            border-color: #14532d !important;
            color: #ffffff !important;
        }
        div[data-testid="stMetric"] {
            background-color: #f0fdf4;
            border: 1.5px solid #22c55e;
            border-radius: 10px;
            padding: 14px 18px;
        }
        div[data-testid="stMetric"] label,
        div[data-testid="stMetric"] div {
            color: #15803d !important;
            font-weight: 700;
        }
        div[data-testid="stExpander"] {
            background-color: #ffffff !important;
            border: 1.5px solid #22c55e !important;
            border-left: 5px solid #15803d !important;
            border-radius: 10px !important;
            margin-bottom: 12px !important;
            overflow: hidden;
        }
        div[data-testid="stExpander"] summary,
        div[data-testid="stExpander"] summary p,
        div[data-testid="stExpander"] summary span,
        div[data-testid="stExpander"] svg {
            color: #15803d !important;
            font-weight: 700 !important;
        }
        div[data-testid="stExpander"] summary:hover {
            background-color: #f0fdf4 !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

if "request_count" not in st.session_state:
    st.session_state.request_count = 0

if "active_page" not in st.session_state:
    st.session_state.active_page = "SEO Strategy"

MAX_SESSION_REQUESTS = 15

PAGES = [
    "SEO Strategy",
    "On-Page SEO",
    "Off-Page SEO",
    "Technical SEO",
]

with st.sidebar:
    st.markdown(
        """
        <div class="sidebar-brand">
            <div class="sidebar-brand-title">AI SEO Assistant</div>
            <div class="sidebar-brand-sub">Complete SEO Suite</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.markdown("**Navigation**")
    for page_name in PAGES:
        btn_type = "primary" if st.session_state.active_page == page_name else "secondary"
        if st.button(page_name, key=f"nav_{page_name}", type=btn_type, use_container_width=True):
            st.session_state.active_page = page_name
            st.rerun()

    st.divider()
    st.markdown("**Session Info**")
    st.write(f"Requests used: **{st.session_state.request_count} / {MAX_SESSION_REQUESTS}**")


def _check_quota() -> bool:
    if st.session_state.request_count >= MAX_SESSION_REQUESTS:
        st.warning("Session request limit reached.")
        return False
    return True


def _run_with_retry(func, *args, retries: int = 2, delay: float = 1.5, **kwargs):
    last_exc = None
    for attempt in range(retries + 1):
        try:
            return func(*args, **kwargs)
        except Exception as exc:
            last_exc = exc
            msg = str(exc)
            is_transient = (
                "503" in msg
                or "UNAVAILABLE" in msg
                or "high demand" in msg
                or "10054" in msg
                or "forcibly closed" in msg
                or "ConnectionError" in msg
                or "RemoteDisconnected" in msg
            )
            if is_transient and attempt < retries:
                time.sleep(delay * (attempt + 1))
                continue
            raise
    raise last_exc


def _rows_to_csv(rows: list[dict], fieldnames: list[str]) -> str:
    buffer = io.StringIO()
    writer = csv.DictWriter(buffer, fieldnames=fieldnames, extrasaction="ignore")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


def _render_list_card(title: str, items: list[str]) -> None:
    safe_title = html.escape(title)
    if items:
        lis = "".join(f"<li>{html.escape(str(item))}</li>" for item in items)
        body_html = f"<ul>{lis}</ul>"
    else:
        body_html = '<p class="seo-card-body">No items available.</p>'
    st.markdown(
        f"""
        <div class="seo-card">
            <div class="seo-card-title">{safe_title}</div>
            {body_html}
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_html_table(rows: list[dict], columns: list[str]) -> None:
    if not rows:
        st.markdown('<p class="seo-card-body">No rows available.</p>', unsafe_allow_html=True)
        return

    ths = "".join(
        f'<th style="background-color:#15803d;color:#ffffff;padding:10px 12px;text-align:left;border:1px solid #14532d;font-size:14px;">{html.escape(str(col))}</th>'
        for col in columns
    )
    trs = []
    for idx, row in enumerate(rows):
        bg = "#ffffff" if idx % 2 == 0 else "#f0fdf4"
        tds = "".join(
            f'<td style="background-color:{bg};color:#111827;padding:10px 12px;border:1px solid #bbf7d0;font-size:14px;vertical-align:top;">{html.escape(str(row.get(col, "")))}</td>'
            for col in columns
        )
        trs.append(f"<tr>{tds}</tr>")

    table_html = f"""
    <div style="overflow-x:auto;margin-bottom:14px;border-radius:8px;border:1.5px solid #22c55e;">
        <table style="width:100%;border-collapse:collapse;">
            <thead><tr>{ths}</tr></thead>
            <tbody>{"".join(trs)}</tbody>
        </table>
    </div>
    """
    st.markdown(table_html, unsafe_allow_html=True)


st.markdown(
    """
    <div class="seo-hero">
        <div class="seo-hero-badge">SEO Intelligence Workspace</div>
        <h1>AI SEO Assistant</h1>
        <p>Keyword Strategy, On-Page SEO Audit, Off-Page Authority, and Technical SEO Optimization</p>
    </div>
    """,
    unsafe_allow_html=True,
)

active_page = st.session_state.active_page

if active_page == "SEO Strategy":
    st.markdown(
        """
        <div class="seo-card">
            <div class="seo-card-title">SEO Strategy Generator</div>
            <p class="seo-card-body">Enter your seed keyword, audience, search intent, and target market to build a structured SEO plan.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        topic = st.text_input("Topic / Seed Keyword", placeholder="e.g., buy ergonomic office chair online")
        target_audience = st.text_input("Target Audience", placeholder="e.g., Remote workers and home office buyers")
    with col2:
        search_intent = st.selectbox(
            "Primary Search Intent",
            ["Informational", "Commercial", "Transactional", "Navigational"],
        )
        region = st.text_input("Target Region / Market", value="Global")

    if st.button("Generate SEO Strategy", type="primary"):
        if not topic.strip():
            st.error("Please enter a topic or seed keyword.")
        elif _check_quota():
            try:
                with st.spinner("Generating SEO strategy..."):
                    strategy = _run_with_retry(
                        generate_seo_strategy,
                        topic=topic.strip(),
                        audience=f"{target_audience.strip() or 'General readers'} ({search_intent} intent)",
                        region=region.strip() or "Global",
                    )
                st.session_state.request_count += 1
                st.session_state["seo_strategy"] = strategy
            except Exception as exc:
                st.error(f"Error: {exc}")

    strategy = st.session_state.get("seo_strategy")
    if strategy:
        st.divider()
        safe_title = html.escape(str(strategy.seo_title))
        safe_desc = html.escape(str(strategy.meta_description))
        st.markdown(
            f"""
            <div class="seo-card">
                <div class="seo-card-title">Meta Tags</div>
                <p class="seo-card-body"><strong>SEO Title:</strong> {safe_title}</p>
                <p class="seo-card-body" style="margin-top: 8px;"><strong>Meta Description:</strong> {safe_desc}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Keyword Ideas")
        kw_rows = [
            {
                "Keyword": kw.keyword,
                "Search Intent": kw.search_intent,
                "Content Angle": kw.content_angle,
            }
            for kw in strategy.keywords
        ]
        if kw_rows:
            _render_html_table(kw_rows, ["Keyword", "Search Intent", "Content Angle"])
            st.download_button(
                label="Download Keywords CSV",
                data=_rows_to_csv(kw_rows, ["Keyword", "Search Intent", "Content Angle"]),
                file_name="seo_keywords.csv",
                mime="text/csv",
            )

        st.markdown("### Content Outline")
        for idx, section in enumerate(strategy.outline, start=1):
            with st.expander(f"{idx}. {section.heading}", expanded=idx <= 2):
                for point in section.key_points:
                    st.write(f"- {point}")

        if strategy.faqs:
            _render_list_card("Frequently Asked Questions (FAQs)", strategy.faqs)

elif active_page == "On-Page SEO":
    st.markdown(
        """
        <div class="seo-card">
            <div class="seo-card-title">On-Page SEO Content Audit</div>
            <p class="seo-card-body">Evaluate your draft article, target keyword placement, meta elements, and topic coverage.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    target_kw = st.text_input("Target Keyword", placeholder="e.g., ergonomic office chair lahore")
    page_title = st.text_input("Current Page Title (Optional)")
    meta_desc = st.text_area("Current Meta Description (Optional)", height=80)
    draft_text = st.text_area("Draft Content / Article Text", height=220)

    if st.button("Run SEO Audit", type="primary"):
        if not target_kw.strip() or not draft_text.strip():
            st.error("Target keyword and draft text are both required.")
        elif _check_quota():
            try:
                with st.spinner("Running on-page SEO audit..."):
                    audit = _run_with_retry(
                        audit_on_page_content,
                        target_kw.strip(),
                        page_title.strip(),
                        meta_desc.strip(),
                        draft_text.strip(),
                    )
                st.session_state.request_count += 1
                st.session_state["audit_report"] = audit
            except Exception as exc:
                st.error(f"Error: {exc}")

    audit = st.session_state.get("audit_report")
    if audit:
        st.divider()
        st.metric("On-Page SEO Score", f"{audit.seo_score} / 100")
        safe_summary = html.escape(str(audit.summary))
        st.markdown(
            f"""
            <div class="seo-card">
                <div class="seo-card-title">Audit Summary</div>
                <p class="seo-card-body">{safe_summary}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        col_a, col_b, col_c = st.columns(3)
        with col_a:
            _render_list_card("Strengths", audit.strengths)
        with col_b:
            _render_list_card("Improvements", audit.improvements)
        with col_c:
            _render_list_card("Missing Topics", audit.missing_topics)

elif active_page == "Off-Page SEO":
    st.markdown(
        """
        <div class="seo-card">
            <div class="seo-card-title">Off-Page SEO & Authority Strategy</div>
            <p class="seo-card-body">Generate white-hat link building tactics, outreach angles, anchor text rules, and brand authority signals.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        niche_topic = st.text_input("Website Niche / Core Topic", placeholder="e.g., B2B SaaS productivity software")
        website_type = st.selectbox(
            "Website Type",
            ["Blog / Content Site", "E-Commerce Store", "SaaS / Tech Product", "Local Business / Service", "Agency / Portfolio"],
        )
    with col2:
        offpage_goal = st.selectbox(
            "Primary Off-Page Goal",
            [
                "Increase Domain Authority & Backlinks",
                "Rank Commercial Product / Service Pages",
                "Build Local Citations & Brand Mentions",
                "Digital PR & Editorial Placements",
            ],
        )
        offpage_region = st.text_input("Target Region / Market", value="Global", key="offpage_region")

    if st.button("Generate Off-Page Plan", type="primary"):
        if not niche_topic.strip():
            st.error("Please enter your website niche or core topic.")
        elif _check_quota():
            try:
                with st.spinner("Generating off-page SEO plan..."):
                    offpage = _run_with_retry(
                        generate_off_page_strategy,
                        niche_or_topic=niche_topic.strip(),
                        website_type=website_type,
                        primary_goal=offpage_goal,
                        region=offpage_region.strip() or "Global",
                    )
                st.session_state.request_count += 1
                st.session_state["offpage_report"] = offpage
            except Exception as exc:
                st.error(f"Error: {exc}")

    offpage = st.session_state.get("offpage_report")
    if offpage:
        st.divider()
        safe_offpage_summary = html.escape(str(offpage.strategy_summary))
        st.markdown(
            f"""
            <div class="seo-card">
                <div class="seo-card-title">Off-Page Strategy Overview</div>
                <p class="seo-card-body">{safe_offpage_summary}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown("### Backlink & Outreach Opportunities")
        link_rows = [
            {
                "Tactic": item.tactic,
                "Target Sites": item.target_sites,
                "Outreach / Pitch Angle": item.pitch_angle,
            }
            for item in offpage.backlink_opportunities
        ]
        if link_rows:
            _render_html_table(link_rows, ["Tactic", "Target Sites", "Outreach / Pitch Angle"])
            st.download_button(
                label="Download Off-Page Opportunities CSV",
                data=_rows_to_csv(link_rows, ["Tactic", "Target Sites", "Outreach / Pitch Angle"]),
                file_name="offpage_seo_opportunities.csv",
                mime="text/csv",
            )

        col_a, col_b = st.columns(2)
        with col_a:
            _render_list_card("Safe Anchor Text Guidelines", offpage.anchor_text_guidelines)
        with col_b:
            _render_list_card("Brand & Authority Signals", offpage.authority_signals)

        _render_list_card("Step-by-Step Off-Page Action Checklist", offpage.action_checklist)

elif active_page == "Technical SEO":
    st.markdown(
        """
        <div class="seo-card">
            <div class="seo-card-title">Technical SEO Audit & Optimization Plan</div>
            <p class="seo-card-body">Generate crawlability, indexing, Core Web Vitals, and structured data recommendations tailored to your tech stack.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    col1, col2 = st.columns(2)
    with col1:
        site_type = st.text_input("Website / Business Type", placeholder="e.g., Multi-vendor e-commerce store")
        cms_platform = st.selectbox(
            "CMS / Tech Stack",
            ["WordPress", "Shopify", "Next.js / React", "Webflow", "Custom HTML / PHP", "Other"],
        )
    with col2:
        focus_area = st.text_input(
            "Domain or Page Focus (Optional)",
            placeholder="e.g., Product category pages & blog architecture",
        )
        primary_concern = st.selectbox(
            "Primary Technical Priority",
            [
                "Complete Technical SEO Baseline",
                "Crawlability, Indexing & Sitemap",
                "Page Speed & Core Web Vitals",
                "Schema Markup & Rich Results",
                "Site Migration / URL Structure",
            ],
        )

    if st.button("Generate Technical SEO Plan", type="primary"):
        if not site_type.strip():
            st.error("Please enter your website or business type.")
        elif _check_quota():
            try:
                with st.spinner("Generating technical SEO plan..."):
                    tech_report = _run_with_retry(
                        generate_technical_seo_plan,
                        site_type=site_type.strip(),
                        cms_platform=cms_platform,
                        target_url_or_focus=focus_area.strip(),
                        primary_concern=primary_concern,
                    )
                st.session_state.request_count += 1
                st.session_state["technical_report"] = tech_report
            except Exception as exc:
                st.error(f"Error: {exc}")

    tech_report = st.session_state.get("technical_report")
    if tech_report:
        st.divider()
        safe_tech_overview = html.escape(str(tech_report.technical_overview))
        st.markdown(
            f"""
            <div class="seo-card">
                <div class="seo-card-title">Technical SEO Overview</div>
                <p class="seo-card-body">{safe_tech_overview}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        col_a, col_b, col_c = st.columns(3)
        with col_a:
            _render_list_card("Crawlability & Indexing", tech_report.crawlability_indexing)
        with col_b:
            _render_list_card("Speed & Core Web Vitals", tech_report.speed_core_web_vitals)
        with col_c:
            _render_list_card("Schema & Mobile Structure", tech_report.schema_mobile_structure)

        _render_list_card("Priority Technical Fixes", tech_report.priority_fixes)