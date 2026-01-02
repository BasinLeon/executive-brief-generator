"""
BASIN::NEXUS - Executive Signal Brief Generator
Commercial-Grade Version | Screenshot Ready

Author: Leon Basin
Website: basinleon.com
"""

import streamlit as st
from datetime import datetime
import json

# Page Configuration
st.set_page_config(
    page_title="Executive Signal Brief | BASIN::NEXUS",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium Dark Theme CSS
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;500&display=swap');
    
    :root {
        --bg-dark: #0a0a0f;
        --bg-card: #12121a;
        --bg-elevated: #1a1a24;
        --accent-gold: #f4c430;
        --accent-blue: #3b82f6;
        --accent-cyan: #06b6d4;
        --accent-green: #10b981;
        --accent-red: #ef4444;
        --text-primary: #ffffff;
        --text-secondary: #a1a1aa;
        --border-subtle: #27272a;
    }
    
    * {
        font-family: 'Inter', -apple-system, sans-serif;
    }
    
    .stApp {
        background: linear-gradient(180deg, #0a0a0f 0%, #0d0d14 100%);
    }
    
    /* Hide Streamlit branding */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Main Header */
    .nexus-header {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 16px;
        padding: 2rem 2.5rem;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
    }
    
    .nexus-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: linear-gradient(90deg, #f4c430, #3b82f6, #06b6d4);
    }
    
    .nexus-logo {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 0.75rem;
    }
    
    .nexus-logo-icon {
        width: 40px;
        height: 40px;
        background: linear-gradient(135deg, #f4c430 0%, #f59e0b 100%);
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.25rem;
    }
    
    .nexus-logo-text {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
        color: #a1a1aa;
        letter-spacing: 2px;
    }
    
    .nexus-title {
        font-size: 2rem;
        font-weight: 700;
        color: #ffffff;
        margin: 0;
        line-height: 1.2;
    }
    
    .nexus-subtitle {
        font-size: 1rem;
        color: #a1a1aa;
        margin-top: 0.5rem;
    }
    
    .version-badge {
        position: absolute;
        top: 1.5rem;
        right: 1.5rem;
        background: rgba(244, 196, 48, 0.15);
        color: #f4c430;
        padding: 0.35rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        font-family: 'JetBrains Mono', monospace;
        border: 1px solid rgba(244, 196, 48, 0.3);
    }
    
    /* Metric Cards */
    .metrics-grid {
        display: grid;
        grid-template-columns: repeat(4, 1fr);
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    
    .metric-card {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 1.25rem;
        position: relative;
        overflow: hidden;
    }
    
    .metric-card::after {
        content: '';
        position: absolute;
        bottom: 0;
        left: 0;
        right: 0;
        height: 3px;
    }
    
    .metric-card.gold::after { background: #f4c430; }
    .metric-card.blue::after { background: #3b82f6; }
    .metric-card.cyan::after { background: #06b6d4; }
    .metric-card.green::after { background: #10b981; }
    
    .metric-label {
        font-size: 0.75rem;
        color: #71717a;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.5rem;
    }
    
    .metric-value {
        font-size: 1.75rem;
        font-weight: 700;
        color: #ffffff;
        font-family: 'JetBrains Mono', monospace;
    }
    
    .metric-delta {
        font-size: 0.8rem;
        margin-top: 0.35rem;
    }
    
    .metric-delta.positive { color: #10b981; }
    .metric-delta.negative { color: #ef4444; }
    
    /* Signal Tier Cards */
    .signal-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 1rem;
        margin-bottom: 1.5rem;
    }
    
    .signal-card {
        background: #12121a;
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 1rem 1.25rem;
        display: flex;
        align-items: center;
        gap: 1rem;
    }
    
    .signal-icon {
        width: 48px;
        height: 48px;
        border-radius: 10px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 1.5rem;
    }
    
    .signal-icon.hot { background: rgba(239, 68, 68, 0.2); }
    .signal-icon.warm { background: rgba(245, 158, 11, 0.2); }
    .signal-icon.cold { background: rgba(100, 116, 139, 0.2); }
    
    .signal-info h4 {
        color: #ffffff;
        font-size: 0.9rem;
        margin: 0 0 0.25rem 0;
    }
    
    .signal-info p {
        color: #71717a;
        font-size: 0.8rem;
        margin: 0;
    }
    
    .signal-count {
        font-size: 1.5rem;
        font-weight: 700;
        color: #ffffff;
        font-family: 'JetBrains Mono', monospace;
        margin-left: auto;
    }
    
    /* Brief Document */
    .brief-document {
        background: #ffffff;
        border-radius: 12px;
        padding: 2.5rem;
        margin: 1.5rem 0;
        color: #1a1a1a;
        box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.5);
    }
    
    .brief-header {
        border-bottom: 3px solid #1a1a2e;
        padding-bottom: 1.5rem;
        margin-bottom: 1.5rem;
    }
    
    .brief-title {
        font-size: 1.75rem;
        font-weight: 800;
        color: #1a1a2e;
        letter-spacing: 1px;
        margin-bottom: 1rem;
    }
    
    .brief-meta {
        display: grid;
        grid-template-columns: auto 1fr auto 1fr;
        gap: 0.5rem 2rem;
        font-size: 0.85rem;
    }
    
    .brief-meta-label {
        color: #71717a;
        text-transform: uppercase;
        font-size: 0.7rem;
        letter-spacing: 1px;
    }
    
    .brief-meta-value {
        color: #1a1a1a;
        font-weight: 500;
    }
    
    .brief-section {
        margin: 1.5rem 0;
    }
    
    .brief-section-header {
        font-size: 0.9rem;
        font-weight: 700;
        color: #1a1a2e;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.75rem;
        padding-bottom: 0.5rem;
        border-bottom: 1px solid #e5e7eb;
    }
    
    .bluf-box {
        background: linear-gradient(135deg, #1a1a2e 0%, #2d2d44 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 8px;
        margin: 1rem 0;
    }
    
    .bluf-item {
        display: flex;
        gap: 0.75rem;
        margin: 0.75rem 0;
        font-size: 0.95rem;
        line-height: 1.5;
    }
    
    .bluf-icon {
        width: 24px;
        height: 24px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.75rem;
        flex-shrink: 0;
    }
    
    .bluf-icon.signal { background: #3b82f6; }
    .bluf-icon.risk { background: #ef4444; }
    .bluf-icon.action { background: #10b981; }
    
    .assessment-grid {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 1.5rem;
        margin: 1rem 0;
    }
    
    .assessment-column h4 {
        font-size: 0.8rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-bottom: 0.75rem;
        padding-bottom: 0.5rem;
        border-bottom: 2px solid;
    }
    
    .assessment-column.working h4 {
        color: #10b981;
        border-color: #10b981;
    }
    
    .assessment-column.noise h4 {
        color: #ef4444;
        border-color: #ef4444;
    }
    
    .assessment-item {
        display: flex;
        align-items: flex-start;
        gap: 0.5rem;
        font-size: 0.9rem;
        margin: 0.5rem 0;
        color: #374151;
    }
    
    .risk-card {
        background: #fef2f2;
        border-left: 3px solid #ef4444;
        padding: 1rem;
        margin: 0.75rem 0;
        border-radius: 0 6px 6px 0;
    }
    
    .risk-card strong {
        color: #991b1b;
    }
    
    .action-card {
        background: #f0fdf4;
        border-left: 3px solid #10b981;
        padding: 1rem;
        margin: 0.75rem 0;
        border-radius: 0 6px 6px 0;
        display: flex;
        gap: 0.75rem;
    }
    
    .action-number {
        background: #10b981;
        color: white;
        width: 24px;
        height: 24px;
        border-radius: 50%;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 0.75rem;
        font-weight: 600;
        flex-shrink: 0;
    }
    
    .proof-table {
        width: 100%;
        border-collapse: collapse;
        margin: 1rem 0;
    }
    
    .proof-table th {
        background: #f9fafb;
        padding: 0.75rem 1rem;
        text-align: left;
        font-size: 0.75rem;
        text-transform: uppercase;
        letter-spacing: 1px;
        color: #6b7280;
        border-bottom: 1px solid #e5e7eb;
    }
    
    .proof-table td {
        padding: 0.75rem 1rem;
        border-bottom: 1px solid #f3f4f6;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.9rem;
    }
    
    .brief-footer {
        border-top: 1px solid #e5e7eb;
        padding-top: 1rem;
        margin-top: 2rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-size: 0.75rem;
        color: #9ca3af;
    }
    
    /* Pipeline Chart */
    .pipeline-chart {
        background: #12121a;
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 1.5rem;
        margin: 1rem 0;
    }
    
    .pipeline-bar {
        height: 40px;
        border-radius: 8px;
        background: #1a1a24;
        margin: 0.5rem 0;
        position: relative;
        overflow: hidden;
    }
    
    .pipeline-fill {
        height: 100%;
        border-radius: 8px;
        display: flex;
        align-items: center;
        padding: 0 1rem;
        font-size: 0.85rem;
        font-weight: 600;
        color: white;
        transition: width 0.5s ease;
    }
    
    .pipeline-fill.target { background: linear-gradient(90deg, #f4c430 0%, #f59e0b 100%); }
    .pipeline-fill.active { background: linear-gradient(90deg, #3b82f6 0%, #2563eb 100%); }
    .pipeline-fill.interview { background: linear-gradient(90deg, #06b6d4 0%, #0891b2 100%); }
    
    /* CTA Section */
    .cta-section {
        background: linear-gradient(135deg, #12121a 0%, #1a1a24 100%);
        border: 1px solid #27272a;
        border-radius: 12px;
        padding: 2rem;
        text-align: center;
        margin-top: 2rem;
    }
    
    .cta-title {
        font-size: 1.25rem;
        font-weight: 600;
        color: #ffffff;
        margin-bottom: 0.5rem;
    }
    
    .cta-subtitle {
        color: #71717a;
        margin-bottom: 1.5rem;
    }
    
    .pro-badge {
        background: linear-gradient(135deg, #f4c430 0%, #f59e0b 100%);
        color: #000;
        padding: 0.25rem 0.75rem;
        border-radius: 20px;
        font-size: 0.7rem;
        font-weight: 700;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    
    /* Company Tags */
    .company-tags {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin: 0.5rem 0;
    }
    
    .company-tag {
        background: #1a1a24;
        border: 1px solid #27272a;
        color: #ffffff;
        padding: 0.35rem 0.75rem;
        border-radius: 6px;
        font-size: 0.8rem;
        font-weight: 500;
    }
    
    /* Sidebar Styling */
    .sidebar-section {
        background: rgba(255, 255, 255, 0.02);
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-radius: 8px;
        padding: 1rem;
        margin: 1rem 0;
    }
    
    .sidebar-section-title {
        font-size: 0.7rem;
        text-transform: uppercase;
        letter-spacing: 1.5px;
        color: #71717a;
        margin-bottom: 0.75rem;
    }
    
    /* Streamlit overrides */
    .stButton > button {
        background: linear-gradient(135deg, #f4c430 0%, #f59e0b 100%) !important;
        color: #000 !important;
        border: none !important;
        padding: 0.75rem 2rem !important;
        font-size: 1rem !important;
        font-weight: 600 !important;
        border-radius: 8px !important;
        width: 100% !important;
        transition: all 0.2s ease !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 10px 20px rgba(244, 196, 48, 0.3) !important;
    }
    
    .stDownloadButton > button {
        background: transparent !important;
        border: 1px solid #27272a !important;
        color: #ffffff !important;
    }
    
    .stDownloadButton > button:hover {
        border-color: #f4c430 !important;
        color: #f4c430 !important;
    }
    
    /* Responsive */
    @media (max-width: 768px) {
        .metrics-grid { grid-template-columns: repeat(2, 1fr); }
        .signal-grid { grid-template-columns: 1fr; }
        .assessment-grid { grid-template-columns: 1fr; }
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown("""
<div class="nexus-header">
    <div class="version-badge">v9.0</div>
    <div class="nexus-logo">
        <div class="nexus-logo-icon">⚡</div>
        <span class="nexus-logo-text">BASIN :: NEXUS</span>
    </div>
    <h1 class="nexus-title">Executive Signal Brief Generator</h1>
    <p class="nexus-subtitle">Transform pipeline data into decision-grade executive documents</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0;">
        <div style="font-family: 'JetBrains Mono', monospace; color: #f4c430; font-size: 0.8rem; letter-spacing: 2px;">BASIN :: NEXUS</div>
        <div style="font-size: 0.75rem; color: #71717a; margin-top: 0.25rem;">Signal Brief Generator</div>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("---")
    
    # Document Configuration
    st.markdown('<div class="sidebar-section-title">📋 Document Details</div>', unsafe_allow_html=True)
    recipient = st.text_input("To", value="Executive Review Board", label_visibility="collapsed", placeholder="To:")
    author = st.text_input("From", value="Leon Basin, Revenue Architect", label_visibility="collapsed", placeholder="From:")
    subject = st.text_input("Subject", value="GTM Signal and Pipeline Health Review", label_visibility="collapsed", placeholder="Subject:")
    
    st.markdown("---")
    
    # Pipeline Metrics
    st.markdown('<div class="sidebar-section-title">📊 Pipeline Metrics</div>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        target_pipeline = st.number_input("Target ($K)", value=180, step=10)
    with col2:
        velocity = st.number_input("Velocity (%)", value=12, step=1)
    
    col3, col4 = st.columns(2)
    with col3:
        active_pipeline = st.number_input("Active ($M)", value=2.8, step=0.1, format="%.1f")
    with col4:
        interview_pipeline = st.number_input("Interview ($M)", value=1.8, step=0.1, format="%.1f")
    
    st.markdown("---")
    
    # Signal Distribution
    st.markdown('<div class="sidebar-section-title">🎯 Signal Distribution</div>', unsafe_allow_html=True)
    
    col5, col6, col7 = st.columns(3)
    with col5:
        hot_deals = st.number_input("🔥 HOT", value=3, min_value=0)
    with col6:
        warm_deals = st.number_input("⚡ WARM", value=8, min_value=0)
    with col7:
        cold_deals = st.number_input("❄️ COLD", value=5, min_value=0)
    
    st.markdown("---")
    
    # Active Companies
    st.markdown('<div class="sidebar-section-title">🏢 Active Companies</div>', unsafe_allow_html=True)
    companies = st.text_area(
        "Companies",
        value="NVIDIA\neBay\nLinkedIn\nFYM Partners\nTechFlow\nTrust in Soda",
        height=120,
        label_visibility="collapsed"
    )
    
    st.markdown("---")
    
    # Resources
    st.markdown("""
    <div style="text-align: center; padding: 1rem 0; font-size: 0.75rem;">
        <a href="https://basinleon.com" style="color: #71717a; text-decoration: none;">basinleon.com</a>
        <span style="color: #27272a; margin: 0 0.5rem;">|</span>
        <a href="https://github.com/BasinLeon" style="color: #71717a; text-decoration: none;">GitHub</a>
    </div>
    """, unsafe_allow_html=True)

# Main Dashboard
total_deals = hot_deals + warm_deals + cold_deals
stall_rate = round((cold_deals / total_deals * 100) if total_deals > 0 else 0)
company_list = [c.strip() for c in companies.split('\n') if c.strip()]

# Metrics Grid
st.markdown(f"""
<div class="metrics-grid">
    <div class="metric-card gold">
        <div class="metric-label">Target Pipeline</div>
        <div class="metric-value">${target_pipeline}K</div>
        <div class="metric-delta positive">GROSS</div>
    </div>
    <div class="metric-card blue">
        <div class="metric-label">Active Pipeline</div>
        <div class="metric-value">${active_pipeline}M</div>
        <div class="metric-delta positive">{total_deals} opportunities</div>
    </div>
    <div class="metric-card cyan">
        <div class="metric-label">Interview Stage</div>
        <div class="metric-value">${interview_pipeline}M</div>
        <div class="metric-delta positive">Late stage</div>
    </div>
    <div class="metric-card green">
        <div class="metric-label">Velocity</div>
        <div class="metric-value">+{velocity}%</div>
        <div class="metric-delta {'positive' if velocity > 0 else 'negative'}">{'▲ Growing' if velocity > 0 else '▼ Declining'}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Signal Distribution
st.markdown(f"""
<div class="signal-grid">
    <div class="signal-card">
        <div class="signal-icon hot">🔥</div>
        <div class="signal-info">
            <h4>HOT Deals</h4>
            <p>Score 75+ | Priority outreach</p>
        </div>
        <div class="signal-count">{hot_deals}</div>
    </div>
    <div class="signal-card">
        <div class="signal-icon warm">⚡</div>
        <div class="signal-info">
            <h4>WARM Deals</h4>
            <p>Score 50-74 | Nurture sequence</p>
        </div>
        <div class="signal-count">{warm_deals}</div>
    </div>
    <div class="signal-card">
        <div class="signal-icon cold">❄️</div>
        <div class="signal-info">
            <h4>COLD Deals</h4>
            <p>Score &lt;50 | Review needed</p>
        </div>
        <div class="signal-count">{cold_deals}</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Pipeline Visualization
max_val = max(active_pipeline, interview_pipeline, target_pipeline / 1000)
st.markdown(f"""
<div class="pipeline-chart">
    <div style="font-size: 0.8rem; color: #71717a; text-transform: uppercase; letter-spacing: 1px; margin-bottom: 1rem;">Pipeline Distribution</div>
    <div class="pipeline-bar">
        <div class="pipeline-fill target" style="width: {(target_pipeline/1000/max_val)*100}%">Target ${target_pipeline}K</div>
    </div>
    <div class="pipeline-bar">
        <div class="pipeline-fill active" style="width: {(active_pipeline/max_val)*100}%">Active ${active_pipeline}M</div>
    </div>
    <div class="pipeline-bar">
        <div class="pipeline-fill interview" style="width: {(interview_pipeline/max_val)*100}%">Interview ${interview_pipeline}M</div>
    </div>
</div>
""", unsafe_allow_html=True)

# Active Companies
st.markdown('<div style="font-size: 0.8rem; color: #71717a; text-transform: uppercase; letter-spacing: 1px; margin: 1rem 0 0.5rem 0;">Active Companies</div>', unsafe_allow_html=True)
company_tags_html = ''.join([f'<span class="company-tag">{c}</span>' for c in company_list])
st.markdown(f'<div class="company-tags">{company_tags_html}</div>', unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# Generate Button
if st.button("⚡ GENERATE EXECUTIVE BRIEF", use_container_width=True):
    
    # BLUF calculations
    bluf_signal = f"Pipeline velocity is positive (+{velocity}%) with ${active_pipeline}M active and {hot_deals} HOT deals ready for priority outreach."
    bluf_risk = f"Pipeline value may be inflated by approximately {stall_rate}% due to {cold_deals} stalled 'Freezer' deals requiring review or purge."
    bluf_action = f"Consolidate focus on HOT-scored opportunities and implement Kill/Promote decision rule for stalled accounts."
    
    if velocity <= 0:
        bluf_signal = f"Pipeline velocity is negative ({velocity}%) — immediate intervention required to restore momentum."
    
    if stall_rate <= 25:
        bluf_risk = f"Stall rate at {stall_rate}% is within acceptable range. Maintain current qualification discipline."
    
    # Generate the brief document
    st.markdown(f"""
    <div class="brief-document">
        <div class="brief-header">
            <div class="brief-title">EXECUTIVE GTM SIGNAL BRIEF</div>
            <div class="brief-meta">
                <span class="brief-meta-label">TO:</span>
                <span class="brief-meta-value">{recipient}</span>
                <span class="brief-meta-label">FROM:</span>
                <span class="brief-meta-value">{author}</span>
                <span class="brief-meta-label">DATE:</span>
                <span class="brief-meta-value">{datetime.now().strftime('%B %d, %Y')}</span>
                <span class="brief-meta-label">SUBJECT:</span>
                <span class="brief-meta-value">{subject}</span>
            </div>
        </div>
        
        <div class="brief-section">
            <div class="brief-section-header">1) Bottom Line Up Front (BLUF)</div>
            <div class="bluf-box">
                <div class="bluf-item">
                    <div class="bluf-icon signal">📊</div>
                    <div><strong>Signal:</strong> {bluf_signal}</div>
                </div>
                <div class="bluf-item">
                    <div class="bluf-icon risk">⚠️</div>
                    <div><strong>Risk:</strong> {bluf_risk}</div>
                </div>
                <div class="bluf-item">
                    <div class="bluf-icon action">✓</div>
                    <div><strong>Decision Required:</strong> {bluf_action}</div>
                </div>
            </div>
        </div>
        
        <div class="brief-section">
            <div class="brief-section-header">2) Current State Assessment</div>
            <p style="color: #374151; line-height: 1.7; margin: 0.75rem 0;">
                <strong>Pipeline Fragmentation:</strong> Deal context is split across "War Room" CSVs (prioritized outreach) and "Network" tracking, creating a recurring weekly reconciliation drag (estimated 4 hours).
            </p>
            <p style="color: #374151; line-height: 1.7; margin: 0.75rem 0;">
                <strong>Stalled Inventory:</strong> The "Freezer" contains {cold_deals} high-potential logos ({', '.join(company_list[-2:]) if len(company_list) >= 2 else 'stalled accounts'}) with no movement since late November, creating false coverage in the forecast.
            </p>
            <p style="color: #374151; line-height: 1.7; margin: 0.75rem 0;">
                <strong>Active Velocity:</strong> "Fractional" pipeline shows healthy motion, with {', '.join(company_list[:2]) if len(company_list) >= 2 else 'key accounts'} advancing into proposal or active stages.
            </p>
        </div>
        
        <div class="brief-section">
            <div class="brief-section-header">3) Signal Assessment</div>
            <div class="assessment-grid">
                <div class="assessment-column working">
                    <h4>What Is Working (Signal)</h4>
                    <div class="assessment-item">✓ Visual prioritization engine correctly surfaces velocity. {hot_deals} HOT deals identified.</div>
                    <div class="assessment-item">✓ "War Room" inputs are high-quality, requiring immediate next-step enforcement.</div>
                    <div class="assessment-item">✓ Lead quality in active pipeline trending positive at +{velocity}%.</div>
                </div>
                <div class="assessment-column noise">
                    <h4>What Is Not Working (Noise)</h4>
                    <div class="assessment-item">✗ {cold_deals} "Zombie deals" stuck in "Stalled" with reactivation dates drifting.</div>
                    <div class="assessment-item">✗ Weekly status reporting still requires cross-referencing multiple sources.</div>
                    <div class="assessment-item">✗ "Network" and "War Room" tracking need consolidation.</div>
                </div>
            </div>
        </div>
        
        <div class="brief-section">
            <div class="brief-section-header">4) Risks and Constraints</div>
            <div class="risk-card">
                <strong>Forecast drift:</strong> Without a hard "Kill/Promote" rule, forecast is inflated by approximately {stall_rate}% due to inactive "Freezer" deals.
            </div>
            <div class="risk-card">
                <strong>Input discipline:</strong> Signal quality depends on disciplined inputs. Stalled dates must be treated as constraints, not suggestions.
            </div>
        </div>
        
        <div class="brief-section">
            <div class="brief-section-header">5) Recommended Actions (This Week)</div>
            <div class="action-card">
                <div class="action-number">1</div>
                <div><strong>Purge the Freezer:</strong> Mark stalled accounts as Closed/Lost if there is no engagement by end of week.</div>
            </div>
            <div class="action-card">
                <div class="action-number">2</div>
                <div><strong>Consolidate signal:</strong> Adopt this Signal Brief as the single source of truth and stop manual CSV reconciliation.</div>
            </div>
            <div class="action-card">
                <div class="action-number">3</div>
                <div><strong>Standardize review:</strong> Use this document as the default Friday review artifact to force decisions, not status recitation.</div>
            </div>
        </div>
        
        <div class="brief-section">
            <div class="brief-section-header">6) Proof of Work</div>
            <table class="proof-table">
                <thead>
                    <tr>
                        <th>Metric</th>
                        <th>Value</th>
                        <th>Status</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td>Active Pipeline</td>
                        <td>${active_pipeline}M</td>
                        <td style="color: #10b981;">● Healthy</td>
                    </tr>
                    <tr>
                        <td>Interview Stage</td>
                        <td>${interview_pipeline}M</td>
                        <td style="color: #10b981;">● On Track</td>
                    </tr>
                    <tr>
                        <td>HOT Deals</td>
                        <td>{hot_deals}</td>
                        <td style="color: #10b981;">● Priority</td>
                    </tr>
                    <tr>
                        <td>WARM Deals</td>
                        <td>{warm_deals}</td>
                        <td style="color: #f59e0b;">● Nurturing</td>
                    </tr>
                    <tr>
                        <td>COLD/Stalled</td>
                        <td>{cold_deals}</td>
                        <td style="color: #ef4444;">● Review</td>
                    </tr>
                    <tr>
                        <td>Velocity</td>
                        <td>+{velocity}%</td>
                        <td style="color: #10b981;">● Positive</td>
                    </tr>
                    <tr>
                        <td>Active Companies</td>
                        <td>{len(company_list)}</td>
                        <td style="color: #3b82f6;">● Tracked</td>
                    </tr>
                </tbody>
            </table>
        </div>
        
        <div class="brief-footer">
            <div><strong>{author.split(',')[0].upper()}</strong> // REVENUE ARCHITECT</div>
            <div>EXECUTIVE GTM SIGNAL ENGINE</div>
            <div>PAGE 1 OF 1</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Download button
    brief_text = f"""
═══════════════════════════════════════════════════════════════════════════════
                          EXECUTIVE GTM SIGNAL BRIEF
═══════════════════════════════════════════════════════════════════════════════

TO:       {recipient}
FROM:     {author}
DATE:     {datetime.now().strftime('%B %d, %Y')}
SUBJECT:  {subject}

───────────────────────────────────────────────────────────────────────────────
1) BOTTOM LINE UP FRONT (BLUF)
───────────────────────────────────────────────────────────────────────────────

• SIGNAL: {bluf_signal}

• RISK: {bluf_risk}

• ACTION: {bluf_action}

───────────────────────────────────────────────────────────────────────────────
2) CURRENT STATE ASSESSMENT
───────────────────────────────────────────────────────────────────────────────

• Active Pipeline: ${active_pipeline}M across {total_deals} tracked opportunities
• Interview Stage: ${interview_pipeline}M in late-stage discussions  
• Key Accounts: {', '.join(company_list)}
• Velocity Trend: +{velocity}%

───────────────────────────────────────────────────────────────────────────────
3) SIGNAL ASSESSMENT
───────────────────────────────────────────────────────────────────────────────

WORKING (SIGNAL):
  ✓ {hot_deals} HOT deals ready for priority outreach
  ✓ Lead quality trending positive
  ✓ Visual prioritization engine functioning

NOT WORKING (NOISE):
  ✗ {cold_deals} stalled "zombie" deals inflating forecast
  ✗ Manual reconciliation still required
  ✗ Tracking fragmentation across sources

───────────────────────────────────────────────────────────────────────────────
4) RISKS AND CONSTRAINTS  
───────────────────────────────────────────────────────────────────────────────

• Forecast drift: ~{stall_rate}% inflation from stalled deals
• Input discipline: Stalled dates must be enforced as constraints

───────────────────────────────────────────────────────────────────────────────
5) RECOMMENDED ACTIONS (THIS WEEK)
───────────────────────────────────────────────────────────────────────────────

1. Purge stalled accounts (Closed/Lost if no engagement)
2. Consolidate to single Signal Brief source of truth
3. Use this document for Friday decision reviews

───────────────────────────────────────────────────────────────────────────────
6) PROOF OF WORK
───────────────────────────────────────────────────────────────────────────────

Active Pipeline    │ ${active_pipeline}M     │ ● Healthy
Interview Stage    │ ${interview_pipeline}M     │ ● On Track
HOT Deals          │ {hot_deals}            │ ● Priority
WARM Deals         │ {warm_deals}            │ ● Nurturing
COLD/Stalled       │ {cold_deals}            │ ● Review
Velocity           │ +{velocity}%         │ ● Positive
Active Companies   │ {len(company_list)}            │ ● Tracked

═══════════════════════════════════════════════════════════════════════════════
{author.split(',')[0].upper()} // REVENUE ARCHITECT | EXECUTIVE GTM SIGNAL ENGINE
Generated by BASIN::NEXUS | {datetime.now().strftime('%B %d, %Y at %I:%M %p')}
═══════════════════════════════════════════════════════════════════════════════
"""
    
    st.download_button(
        label="📥 Download Brief (.txt)",
        data=brief_text,
        file_name=f"Executive_Signal_Brief_{datetime.now().strftime('%Y%m%d_%H%M')}.txt",
        mime="text/plain",
        use_container_width=True
    )

# Pro Features CTA
st.markdown("""
<div class="cta-section">
    <span class="pro-badge">COMING SOON</span>
    <h3 class="cta-title" style="margin-top: 1rem;">NEXUS Pro Features</h3>
    <p class="cta-subtitle">PDF export • CRM integration • Automated weekly briefs • Multi-user teams</p>
    <p style="color: #71717a; font-size: 0.85rem;">
        Want early access? Email <strong>Lbasin23@gmail.com</strong> with subject: <em>"Signal received."</em>
    </p>
</div>
""", unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="text-align: center; padding: 2rem; color: #52525b; font-size: 0.8rem; border-top: 1px solid #27272a; margin-top: 2rem;">
    <p style="margin-bottom: 0.5rem;"><strong>BASIN::NEXUS</strong> | Executive Signal Brief Generator</p>
    <p style="margin-bottom: 1rem;">
        <a href="https://basinleon.com" style="color: #71717a;">basinleon.com</a> • 
        <a href="https://github.com/BasinLeon" style="color: #71717a;">GitHub</a> • 
        <a href="https://linkedin.com/in/leonbasin" style="color: #71717a;">LinkedIn</a>
    </p>
    <p style="font-style: italic; color: #71717a;">"Revenue is not arithmetic. It is architecture."</p>
</div>
""", unsafe_allow_html=True)
