import streamlit as st
import pandas as pd
from datetime import date, timedelta
from database import create_tables, get_connection
from auth import register_user, login_user
from npa_logic import calculate_npa, get_patterns, get_future_risks, get_cumulative_impact
from suggestions import get_suggestions, get_invisible_impact_report, get_lifestyle_impact_summary
from visualizations import usage_pie, npa_trend, usage_bar, impact_gauge
import plotly.express as px

st.set_page_config("Nature Payback Analyzer", layout="wide", page_icon="🌱", initial_sidebar_state="expanded")
create_tables()

# Enhanced CSS for absolutely amazing, modern frontend
st.markdown("""
<style>
    /* Import Advanced Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=Poppins:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap');

    /* Global Styles with Advanced Animations */
    * {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        transition: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* Advanced Background with Animated Gradient */
    .stApp {
        background: linear-gradient(-45deg, #f8fafc, #f1f5f9, #e2e8f0, #f0fdf4, #ecfdf5);
        background-size: 400% 400%;
        animation: gradientShift 15s ease infinite;
        min-height: 100vh;
    }

    @keyframes gradientShift {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    /* Floating Elements Animation */
    @keyframes float {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-10px); }
    }

    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.7; }
    }

    @keyframes slideInUp {
        from { transform: translateY(30px); opacity: 0; }
        to { transform: translateY(0); opacity: 1; }
    }

    /* Main Header with Advanced Gradient and Glow */
    .main-header {
        font-size: 4em;
        font-weight: 900;
        background: linear-gradient(135deg,
            #10b981 0%,
            #059669 15%,
            #047857 30%,
            #065f46 45%,
            #064e3b 60%,
            #047857 75%,
            #059669 90%,
            #10b981 100%);
        background-size: 200% 200%;
        animation: gradientFlow 3s ease-in-out infinite;
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        text-align: center;
        margin: 40px 0 30px 0;
        text-shadow: 0 0 40px rgba(16, 185, 129, 0.3);
        letter-spacing: -0.03em;
        line-height: 1.1;
        position: relative;
    }

    .main-header::after {
        content: '';
        position: absolute;
        bottom: -10px;
        left: 50%;
        transform: translateX(-50%);
        width: 100px;
        height: 4px;
        background: linear-gradient(90deg, #10b981, #059669, #047857);
        border-radius: 2px;
        animation: slideInUp 1s ease-out 0.5s both;
    }

    @keyframes gradientFlow {
        0%, 100% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
    }

    /* Sub Headers with Enhanced Styling */
    .sub-header {
        font-size: 2.2em;
        font-weight: 700;
        color: #1e293b;
        margin: 30px 0 25px 0;
        padding: 15px 25px;
        border-radius: 15px;
        background: linear-gradient(135deg,
            rgba(16, 185, 129, 0.1) 0%,
            rgba(16, 185, 129, 0.05) 50%,
            rgba(34, 197, 94, 0.1) 100%);
        border: 2px solid transparent;
        border-image: linear-gradient(135deg, #10b981, #059669) 1;
        backdrop-filter: blur(10px);
        text-align: center;
        position: relative;
        overflow: hidden;
        animation: slideInUp 0.8s ease-out both;
    }

    .sub-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg, transparent, rgba(16, 185, 129, 0.1), transparent);
        animation: shimmer 2s infinite;
    }

    @keyframes shimmer {
        0% { left: -100%; }
        100% { left: 100%; }
    }

    /* Advanced Metric Cards with Glassmorphism and Animations */
    .metric-card {
        background: linear-gradient(135deg,
            rgba(255, 255, 255, 0.95) 0%,
            rgba(255, 255, 255, 0.9) 25%,
            rgba(255, 255, 255, 0.85) 50%,
            rgba(255, 255, 255, 0.9) 75%,
            rgba(255, 255, 255, 0.95) 100%);
        backdrop-filter: blur(20px);
        border: 1px solid rgba(16, 185, 129, 0.2);
        padding: 35px;
        border-radius: 25px;
        box-shadow:
            0 8px 32px rgba(16, 185, 129, 0.12),
            0 2px 8px rgba(0, 0, 0, 0.08),
            inset 0 1px 0 rgba(255, 255, 255, 0.8);
        margin: 20px 0;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
        animation: slideInUp 0.6s ease-out both;
        animation-delay: calc(var(--i, 0) * 0.1s);
    }

    .metric-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 6px;
        background: linear-gradient(90deg,
            #10b981 0%,
            #059669 25%,
            #047857 50%,
            #065f46 75%,
            #064e3b 100%);
        border-radius: 25px 25px 0 0;
        animation: gradientFlow 2s ease-in-out infinite;
    }

    .metric-card::after {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: radial-gradient(circle, rgba(16, 185, 129, 0.03) 0%, transparent 70%);
        opacity: 0;
        transition: opacity 0.3s ease;
        pointer-events: none;
    }

    .metric-card:hover {
        transform: translateY(-8px) scale(1.02);
        box-shadow:
            0 20px 60px rgba(16, 185, 129, 0.2),
            0 8px 20px rgba(0, 0, 0, 0.12),
            inset 0 1px 0 rgba(255, 255, 255, 0.9);
        animation: float 3s ease-in-out infinite;
    }

    .metric-card:hover::after {
        opacity: 1;
    }

    .metric-card h3 {
        color: #374151;
        font-size: 1.2em;
        font-weight: 600;
        margin-bottom: 12px;
        display: flex;
        align-items: center;
        gap: 10px;
        position: relative;
        z-index: 2;
    }

    .metric-card h3::before {
        content: '';
        width: 8px;
        height: 8px;
        background: linear-gradient(135deg, #10b981, #059669);
        border-radius: 50%;
        animation: pulse 2s infinite;
    }

    .metric-card h2 {
        color: #111827;
        font-size: 2.5em;
        font-weight: 800;
        margin: 0;
        background: linear-gradient(135deg,
            #10b981 0%,
            #059669 50%,
            #047857 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        position: relative;
        z-index: 2;
        text-shadow: 0 2px 4px rgba(16, 185, 129, 0.1);
    }

    /* Enhanced Suggestion Boxes with Advanced Effects */
    .suggestion-box {
        background: linear-gradient(135deg,
            rgba(16, 185, 129, 0.08) 0%,
            rgba(16, 185, 129, 0.04) 50%,
            rgba(34, 197, 94, 0.08) 100%);
        border: 2px solid transparent;
        border-image: linear-gradient(135deg,
            rgba(16, 185, 129, 0.3) 0%,
            rgba(34, 197, 94, 0.3) 100%) 1;
        padding: 25px;
        border-radius: 20px;
        margin: 15px 0;
        border-left: 5px solid #10b981;
        box-shadow: 0 4px 20px rgba(16, 185, 129, 0.08);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
        animation: slideInUp 0.6s ease-out both;
        animation-delay: calc(var(--i, 0) * 0.1s);
    }

    .suggestion-box::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 4px;
        background: linear-gradient(90deg,
            #10b981 0%,
            #059669 25%,
            #047857 50%,
            #065f46 75%,
            #064e3b 100%);
        opacity: 0;
        transition: opacity 0.4s ease;
        animation: gradientFlow 3s ease-in-out infinite;
    }

    .suggestion-box::after {
        content: '';
        position: absolute;
        top: 0;
        right: 0;
        width: 100px;
        height: 100%;
        background: linear-gradient(135deg,
            transparent 0%,
            rgba(16, 185, 129, 0.05) 50%,
            transparent 100%);
        transform: translateX(100%);
        transition: transform 0.6s ease;
    }

    .suggestion-box:hover {
        transform: translateX(8px) scale(1.01);
        box-shadow: 0 12px 40px rgba(16, 185, 129, 0.15);
        background: linear-gradient(135deg,
            rgba(16, 185, 129, 0.12) 0%,
            rgba(16, 185, 129, 0.06) 50%,
            rgba(34, 197, 94, 0.12) 100%);
        border-image: linear-gradient(135deg,
            rgba(16, 185, 129, 0.5) 0%,
            rgba(34, 197, 94, 0.5) 100%) 1;
    }

    .suggestion-box:hover::before {
        opacity: 1;
    }

    .suggestion-box:hover::after {
        transform: translateX(0);
    }

    /* Advanced Achievement Badges */
    .achievement-badge {
        background: linear-gradient(135deg,
            #fbbf24 0%,
            #f59e0b 25%,
            #d97706 50%,
            #f59e0b 75%,
            #fbbf24 100%);
        background-size: 200% 200%;
        animation: gradientFlow 2s ease-in-out infinite;
        color: #92400e;
        padding: 25px;
        border-radius: 50%;
        text-align: center;
        font-weight: 800;
        font-size: 1.2em;
        box-shadow:
            0 8px 25px rgba(251, 191, 36, 0.3),
            inset 0 2px 4px rgba(255, 255, 255, 0.2);
        margin: 20px 0;
        border: 4px solid rgba(255, 255, 255, 0.9);
        position: relative;
        overflow: hidden;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        animation: slideInUp 0.8s ease-out both, float 4s ease-in-out infinite 1s;
    }

    .achievement-badge::before {
        content: '';
        position: absolute;
        top: -50%;
        left: -50%;
        width: 200%;
        height: 200%;
        background: linear-gradient(45deg,
            transparent 0%,
            rgba(255, 255, 255, 0.4) 50%,
            transparent 100%);
        transform: rotate(45deg);
        transition: all 0.6s ease;
        animation: shine 3s ease-in-out infinite;
    }

    .achievement-badge:hover {
        transform: scale(1.1) rotate(5deg);
        box-shadow:
            0 15px 40px rgba(251, 191, 36, 0.4),
            inset 0 2px 8px rgba(255, 255, 255, 0.3);
    }

    .achievement-badge:hover::before {
        animation: shine 1.5s ease-in-out;
    }

    @keyframes shine {
        0% { transform: translateX(-100%) translateY(-100%) rotate(45deg); }
        100% { transform: translateX(100%) translateY(100%) rotate(45deg); }
    }

    /* Ultra-Modern Enhanced Buttons */
    .stButton>button {
        background: linear-gradient(135deg,
            #10b981 0%,
            #059669 25%,
            #047857 50%,
            #065f46 75%,
            #064e3b 100%);
        background-size: 200% 200%;
        animation: gradientFlow 3s ease-in-out infinite;
        color: white;
        border: none;
        border-radius: 15px;
        padding: 16px 32px;
        font-weight: 700;
        font-size: 1.1em;
        box-shadow:
            0 8px 25px rgba(16, 185, 129, 0.4),
            inset 0 1px 0 rgba(255, 255, 255, 0.2);
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        position: relative;
        overflow: hidden;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        animation: slideInUp 0.6s ease-out both;
    }

    .stButton>button::before {
        content: '';
        position: absolute;
        top: 0;
        left: -100%;
        width: 100%;
        height: 100%;
        background: linear-gradient(90deg,
            transparent 0%,
            rgba(255, 255, 255, 0.3) 50%,
            transparent 100%);
        transition: left 0.6s ease;
    }

    .stButton>button::after {
        content: '';
        position: absolute;
        top: 50%;
        left: 50%;
        width: 0;
        height: 0;
        background: rgba(255, 255, 255, 0.2);
        border-radius: 50%;
        transform: translate(-50%, -50%);
        transition: width 0.6s ease, height 0.6s ease;
    }

    .stButton>button:hover {
        background: linear-gradient(135deg,
            #059669 0%,
            #047857 25%,
            #065f46 50%,
            #064e3b 75%,
            #047857 100%);
        box-shadow:
            0 15px 40px rgba(16, 185, 129, 0.5),
            inset 0 2px 4px rgba(255, 255, 255, 0.1);
        transform: translateY(-4px) scale(1.05);
    }

    .stButton>button:hover::before {
        left: 100%;
    }

    .stButton>button:hover::after {
        width: 300px;
        height: 300px;
    }

    .stButton>button:active {
        transform: translateY(-2px) scale(1.02);
        box-shadow: 0 5px 15px rgba(16, 185, 129, 0.3);
    }

    /* Primary Button Style */
    button[kind="primary"] {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%) !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 14px 28px !important;
        font-weight: 700 !important;
        font-size: 1.1em !important;
        text-transform: uppercase !important;
        letter-spacing: 0.5px !important;
        box-shadow: 0 6px 20px rgba(16, 185, 129, 0.35) !important;
    }

    button[kind="primary"]:hover {
        background: linear-gradient(135deg, #059669 0%, #047857 100%) !important;
        box-shadow: 0 8px 25px rgba(16, 185, 129, 0.4) !important;
        transform: translateY(-2px) !important;
    }

    /* Ultra-Modern Sidebar */
    .css-1d391kg, .css-1lcbmhc {
        background: linear-gradient(180deg,
            rgba(240, 253, 244, 0.95) 0%,
            rgba(220, 252, 231, 0.9) 50%,
            rgba(187, 247, 208, 0.95) 100%);
        backdrop-filter: blur(20px);
        border-right: 3px solid transparent;
        border-image: linear-gradient(180deg,
            rgba(16, 185, 129, 0.3) 0%,
            rgba(34, 197, 94, 0.2) 50%,
            rgba(16, 185, 129, 0.3) 100%) 1;
        box-shadow: inset -5px 0 15px rgba(16, 185, 129, 0.1);
    }

    /* Advanced Tab Styling */
    .stTabs [data-baseweb="tab-list"] {
        gap: 12px;
        background: linear-gradient(135deg,
            rgba(255, 255, 255, 0.9) 0%,
            rgba(255, 255, 255, 0.8) 50%,
            rgba(255, 255, 255, 0.9) 100%);
        backdrop-filter: blur(15px);
        border-radius: 20px;
        padding: 12px;
        border: 2px solid transparent;
        border-image: linear-gradient(135deg,
            rgba(16, 185, 129, 0.2) 0%,
            rgba(34, 197, 94, 0.2) 100%) 1;
        box-shadow: 0 8px 32px rgba(16, 185, 129, 0.1);
        animation: slideInUp 0.8s ease-out both;
    }

    .stTabs [data-baseweb="tab"] {
        background: transparent;
        border-radius: 15px;
        color: #6b7280;
        font-weight: 600;
        transition: all 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        border: none;
        position: relative;
        overflow: hidden;
    }

    .stTabs [data-baseweb="tab"]::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: linear-gradient(135deg,
            rgba(16, 185, 129, 0.1) 0%,
            rgba(34, 197, 94, 0.1) 100%);
        opacity: 0;
        transition: opacity 0.3s ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        background: rgba(16, 185, 129, 0.08);
        color: #059669;
        transform: translateY(-2px);
    }

    .stTabs [data-baseweb="tab"]:hover::before {
        opacity: 1;
    }

    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background: linear-gradient(135deg,
            #10b981 0%,
            #059669 25%,
            #047857 50%,
            #065f46 75%,
            #064e3b 100%);
        background-size: 200% 200%;
        animation: gradientFlow 2s ease-in-out infinite;
        color: white;
        box-shadow:
            0 8px 25px rgba(16, 185, 129, 0.4),
            inset 0 1px 0 rgba(255, 255, 255, 0.2);
        transform: translateY(-2px);
    }

    /* Enhanced Form Styling */
    .stForm {
        background: linear-gradient(135deg,
            rgba(255, 255, 255, 0.95) 0%,
            rgba(255, 255, 255, 0.9) 25%,
            rgba(255, 255, 255, 0.85) 50%,
            rgba(255, 255, 255, 0.9) 75%,
            rgba(255, 255, 255, 0.95) 100%);
        backdrop-filter: blur(25px);
        border: 2px solid transparent;
        border-image: linear-gradient(135deg,
            rgba(16, 185, 129, 0.2) 0%,
            rgba(34, 197, 94, 0.2) 100%) 1;
        border-radius: 25px;
        padding: 40px;
        box-shadow:
            0 12px 40px rgba(16, 185, 129, 0.12),
            inset 0 1px 0 rgba(255, 255, 255, 0.8);
        animation: slideInUp 0.8s ease-out both;
    }

    /* Advanced Slider Styling */
    .stSlider [data-baseweb="slider"] {
        background: linear-gradient(90deg,
            #10b981 0%,
            #059669 25%,
            #047857 50%,
            #065f46 75%,
            #064e3b 100%);
        background-size: 200% 200%;
        animation: gradientFlow 2s ease-in-out infinite;
        border-radius: 15px;
        height: 8px;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.3);
    }

    .stSlider [data-baseweb="slider"] .src-slider-track {
        background: linear-gradient(90deg,
            #10b981 0%,
            #059669 50%,
            #047857 100%);
        border-radius: 15px;
    }

    .stSlider [data-baseweb="slider"] .src-slider-thumb {
        background: white;
        border: 3px solid #10b981;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.4);
        transition: all 0.3s ease;
    }

    .stSlider [data-baseweb="slider"] .src-slider-thumb:hover {
        transform: scale(1.2);
        box-shadow: 0 6px 20px rgba(16, 185, 129, 0.5);
    }

    .stSlider [data-baseweb="slider"] .src-slider-thumb {
        background: #10b981;
        box-shadow: 0 2px 8px rgba(34, 197, 94, 0.3);
        border: 3px solid white;
    }

    /* Progress Bar Styling */
    .stProgress > div > div {
        background: linear-gradient(90deg, #10b981, #059669, #047857);
        border-radius: 10px;
    }

    /* Expander Styling */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.1) 0%, rgba(34, 197, 94, 0.05) 100%);
        border: 1px solid rgba(34, 197, 94, 0.2);
        border-radius: 12px;
        font-weight: 600;
        color: #16a34a;
        transition: all 0.3s ease;
    }

    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.15) 0%, rgba(34, 197, 94, 0.08) 100%);
        border-color: rgba(34, 197, 94, 0.3);
    }

    /* DataFrame Styling */
    .stDataFrame {
        border-radius: 12px;
        overflow: hidden;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }

    .stDataFrame thead th {
        background: linear-gradient(135deg, #10b981 0%, #059669 100%);
        color: white;
        font-weight: 600;
        padding: 12px;
        text-align: center;
    }

    .stDataFrame tbody td {
        padding: 10px;
        text-align: center;
        border-bottom: 1px solid rgba(34, 197, 94, 0.1);
    }

    .stDataFrame tbody tr:nth-child(even) {
        background: rgba(34, 197, 94, 0.02);
    }

    .stDataFrame tbody tr:hover {
        background: rgba(34, 197, 94, 0.05);
    }

    /* Footer Styling */
    .footer {
        text-align: center;
        margin-top: 50px;
        color: #6b7280;
        font-size: 0.95em;
        padding: 30px;
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.05) 0%, rgba(34, 197, 94, 0.02) 100%);
        border-radius: 20px;
        border: 1px solid rgba(34, 197, 94, 0.1);
    }

    .footer p {
        margin: 5px 0;
        font-weight: 500;
    }

    /* Info/Success/Error Messages */
    .stAlert {
        border-radius: 12px;
        border: none;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);
    }

    .stSuccess {
        background: linear-gradient(135deg, rgba(34, 197, 94, 0.1) 0%, rgba(34, 197, 94, 0.05) 100%);
        border-left: 4px solid #22c55e;
    }

    .stInfo {
        background: linear-gradient(135deg, rgba(59, 130, 246, 0.1) 0%, rgba(59, 130, 246, 0.05) 100%);
        border-left: 4px solid #3b82f6;
    }

    .stWarning {
        background: linear-gradient(135deg, rgba(251, 191, 36, 0.1) 0%, rgba(251, 191, 36, 0.05) 100%);
        border-left: 4px solid #fbbf24;
    }

    .stError {
        background: linear-gradient(135deg, rgba(239, 68, 68, 0.1) 0%, rgba(239, 68, 68, 0.05) 100%);
        border-left: 4px solid #ef4444;
    }

    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-track {
        background: rgba(34, 197, 94, 0.1);
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(135deg, #10b981, #059669);
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(135deg, #059669, #047857);
    }

    /* Loading Animation */
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.5; }
    }

    .loading {
        animation: pulse 2s cubic-bezier(0.4, 0, 0.6, 1) infinite;
    }

    /* Responsive Design */
    @media (max-width: 768px) {
        .main-header {
            font-size: 2.5em;
        }

        .sub-header {
            font-size: 1.5em;
        }

        .metric-card {
            padding: 20px;
        }

        .metric-card h2 {
            font-size: 1.8em;
        }
    }

    /* Dark mode support (if needed) */
    @media (prefers-color-scheme: dark) {
        .metric-card {
            background: linear-gradient(135deg, rgba(31, 41, 55, 0.95) 0%, rgba(17, 24, 39, 0.9) 100%);
            border-color: rgba(34, 197, 94, 0.3);
        }

        .suggestion-box {
            background: linear-gradient(135deg, rgba(34, 197, 94, 0.15) 0%, rgba(34, 197, 94, 0.08) 100%);
        }
    }

    /* Loading Animation */
    @keyframes spin {
        0% { transform: rotate(0deg); }
        100% { transform: rotate(360deg); }
    }

    .loading-spinner {
        width: 40px;
        height: 40px;
        border: 4px solid rgba(16, 185, 129, 0.2);
        border-left: 4px solid #10b981;
        border-radius: 50%;
        animation: spin 1s linear infinite;
        margin: 20px auto;
    }

    /* Success Animation */
    @keyframes bounceIn {
        0% { transform: scale(0.3); opacity: 0; }
        50% { transform: scale(1.05); }
        70% { transform: scale(0.9); }
        100% { transform: scale(1); opacity: 1; }
    }

    .success-animation {
        animation: bounceIn 0.6s ease-out both;
    }

    /* Enhanced Progress Bars */
    .stProgress > div > div {
        background: linear-gradient(90deg,
            #10b981 0%,
            #059669 50%,
            #047857 100%);
        background-size: 200% 200%;
        animation: gradientFlow 2s ease-in-out infinite;
        border-radius: 10px;
        box-shadow: 0 2px 8px rgba(16, 185, 129, 0.3);
    }

    /* Enhanced Metrics */
    .metric-container {
        background: linear-gradient(135deg,
            rgba(255, 255, 255, 0.9) 0%,
            rgba(255, 255, 255, 0.8) 100%);
        backdrop-filter: blur(15px);
        border: 1px solid rgba(16, 185, 129, 0.15);
        border-radius: 15px;
        padding: 20px;
        margin: 10px 0;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.08);
        transition: all 0.3s ease;
        animation: slideInUp 0.6s ease-out both;
    }

    .metric-container:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 25px rgba(16, 185, 129, 0.12);
    }

    /* Enhanced Info/Warning Boxes */
    .stAlert {
        background: linear-gradient(135deg,
            rgba(255, 255, 255, 0.95) 0%,
            rgba(255, 255, 255, 0.9) 100%);
        backdrop-filter: blur(15px);
        border: 2px solid transparent;
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.08);
        animation: slideInUp 0.6s ease-out both;
    }

    /* Enhanced Select Boxes */
    .stSelectbox > div > div {
        background: linear-gradient(135deg,
            rgba(255, 255, 255, 0.9) 0%,
            rgba(255, 255, 255, 0.8) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(16, 185, 129, 0.15);
        border-radius: 12px;
        transition: all 0.3s ease;
    }

    .stSelectbox > div > div:hover {
        border-color: rgba(16, 185, 129, 0.3);
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.1);
    }

    /* Enhanced Number Input */
    .stNumberInput > div > div > input {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(16, 185, 129, 0.15);
        border-radius: 10px;
        transition: all 0.3s ease;
    }

    .stNumberInput > div > div > input:focus {
        border-color: #10b981;
        box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.1);
    }

    /* Enhanced Text Input */
    .stTextInput > div > div > input {
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(16, 185, 129, 0.15);
        border-radius: 10px;
        transition: all 0.3s ease;
    }

    .stTextInput > div > div > input:focus {
        border-color: #10b981;
        box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.1);
    }

    /* Enhanced Plotly Charts */
    .js-plotly-plot {
        border-radius: 15px;
        box-shadow: 0 8px 25px rgba(16, 185, 129, 0.1);
        background: rgba(255, 255, 255, 0.9) !important;
        backdrop-filter: blur(10px);
        border: 1px solid rgba(16, 185, 129, 0.15);
        animation: slideInUp 0.8s ease-out both;
    }

    /* Enhanced DataFrames */
    .stDataFrame {
        border-radius: 15px;
        box-shadow: 0 4px 15px rgba(16, 185, 129, 0.08);
        background: rgba(255, 255, 255, 0.9);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(16, 185, 129, 0.15);
        animation: slideInUp 0.6s ease-out both;
    }

    /* Enhanced Expander */
    .streamlit-expanderHeader {
        background: linear-gradient(135deg,
            rgba(16, 185, 129, 0.05) 0%,
            rgba(34, 197, 94, 0.05) 100%);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(16, 185, 129, 0.1);
        border-radius: 12px;
        transition: all 0.3s ease;
        font-weight: 600;
    }

    .streamlit-expanderHeader:hover {
        background: linear-gradient(135deg,
            rgba(16, 185, 129, 0.08) 0%,
            rgba(34, 197, 94, 0.08) 100%);
        border-color: rgba(16, 185, 129, 0.2);
    }

    /* Custom Scrollbar */
    ::-webkit-scrollbar {
        width: 8px;
    }

    ::-webkit-scrollbar-track {
        background: rgba(16, 185, 129, 0.1);
        border-radius: 10px;
    }

    ::-webkit-scrollbar-thumb {
        background: linear-gradient(180deg, #10b981, #059669);
        border-radius: 10px;
        box-shadow: inset 0 0 5px rgba(0, 0, 0, 0.1);
    }

    ::-webkit-scrollbar-thumb:hover {
        background: linear-gradient(180deg, #059669, #047857);
    }

</style>
""", unsafe_allow_html=True)

# Sidebar with light theme design
if "user" in st.session_state:
    st.sidebar.markdown(f"""
    <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(16, 185, 129, 0.04) 100%);
                 padding: 20px; border-radius: 15px; margin-bottom: 20px; border: 1px solid rgba(16, 185, 129, 0.15);">
        <h3 style="color: #059669; margin: 0 0 10px 0; display: flex; align-items: center; gap: 10px;">
            👋 Welcome back, {st.session_state['user']}!
        </h3>
        <p style="color: #6b7280; margin: 0; font-size: 0.9em;">
            Ready to make a positive impact today?
        </p>
    </div>
    """, unsafe_allow_html=True)

    df_user = pd.read_sql("SELECT * FROM daily_data WHERE username=? ORDER BY date DESC LIMIT 1",
                          get_connection(), params=(st.session_state["user"],))
    if not df_user.empty:
        latest = df_user.iloc[0]
        col1, col2 = st.sidebar.columns(2)
        with col1:
            st.metric("🏆 Latest NPA", f"{latest['npa_score']:.1f}")
        with col2:
            impact_color = {"Low": "🟢", "Medium": "🟡", "High": "🔴"}[latest['impact_level']]
            st.metric("📊 Impact", f"{impact_color} {latest['impact_level']}")

        # Quick stats
        st.sidebar.markdown("### 📈 Quick Stats")
        col1, col2 = st.sidebar.columns(2)
        with col1:
            st.metric("💚 Health", f"{latest['health_score']:.1f}/10")
        with col2:
            st.metric("🌍 Sustainability", f"{latest['sustainability_score']:.1f}/10")

st.markdown('<h1 class="main-header">🌱 Nature Payback Analyzer</h1>', unsafe_allow_html=True)
st.markdown("""
<div style="text-align: center; margin: 20px 0 40px 0;">
    <p style="font-size: 1.4em; color: #4b5563; font-weight: 500; margin-bottom: 10px;">
        Transform your daily habits into a sustainable future
    </p>
    <p style="font-size: 1.1em; color: #6b7280; max-width: 800px; margin: 0 auto; line-height: 1.6;">
        Discover your invisible environmental impact, optimize your health, and track your journey toward
        a more sustainable lifestyle with our advanced AI-powered analysis system.
    </p>
</div>
""", unsafe_allow_html=True)

# Navigation
if "user" not in st.session_state:
    tab1, tab2, tab3 = st.tabs(["📝 Register", "🔐 Login", "🏠 Home"])

    # Welcome animation for new users
    st.markdown("""
    <div style="text-align: center; margin: 20px 0; animation: slideInUp 1s ease-out;">
        <div style="font-size: 1.2em; color: #6b7280; margin-bottom: 10px;">🌱 Welcome to the Future of Sustainability</div>
        <div style="width: 100px; height: 4px; background: linear-gradient(90deg, #10b981, #059669, #047857);
                    border-radius: 2px; margin: 0 auto; animation: gradientFlow 2s ease-in-out infinite;"></div>
    </div>
    """, unsafe_allow_html=True)
else:
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs(["🏠 Dashboard", "🎯 Goals", "📊 Analytics", "🌍 Community", "👤 Profile", "🚪 Logout"])

if "user" not in st.session_state:
    with tab1:
        st.markdown('<h2 class="sub-header">📝 Create New Account</h2>', unsafe_allow_html=True)
        with st.form("register_form"):
            u = st.text_input("Username")
            p = st.text_input("Password", type="password")
            p_confirm = st.text_input("Confirm Password", type="password")
            submitted = st.form_submit_button("📝 Register")
            if submitted:
                if p != p_confirm:
                    st.error("❌ Passwords do not match")
                elif len(p) < 6:
                    st.error("❌ Password must be at least 6 characters")
                else:
                    error = register_user(u, p)
                    if error is None:
                        st.success("🎉 Registered successfully! Please login.")
                    else:
                        st.error(f"❌ {error}")

    with tab2:
        st.markdown('<h2 class="sub-header">🔐 Login to Your Account</h2>', unsafe_allow_html=True)
        with st.form("login_form"):
            u = st.text_input("Username")
            p = st.text_input("Password", type="password")
            submitted = st.form_submit_button("🚀 Login")
            if submitted:
                user = login_user(u, p)
                if user:
                    st.session_state["user"] = u
                    st.success("🎉 Login successful!")
                    st.balloons()
                    st.rerun()
                else:
                    st.error("❌ Invalid credentials")

    with tab3:
        st.markdown('<h2 class="sub-header">🌍 Global NPA+ Community</h2>', unsafe_allow_html=True)

        # Hero section
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(16, 185, 129, 0.04) 100%);
                     padding: 30px; border-radius: 20px; margin: 20px 0; border: 1px solid rgba(16, 185, 129, 0.15);
                     text-align: center;">
            <h3 style="color: #059669; margin: 0 0 15px 0;">🌱 Join the Sustainability Revolution</h3>
            <p style="color: #4b5563; margin: 0; font-size: 1.1em; line-height: 1.6;">
                Be part of a global community making data-driven decisions for a healthier planet.
                Your daily choices matter more than you think!
            </p>
        </div>
        """, unsafe_allow_html=True)

        # Global stats with enhanced design
        all_data = pd.read_sql("SELECT * FROM daily_data", get_connection())
        if not all_data.empty:
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.markdown("""
                <div class="metric-card" style="text-align: center;">
                    <h3>👥 Active Users</h3>
                    <h2 style="font-size: 2.5em;">{}</h2>
                </div>
                """.format(all_data['username'].nunique()), unsafe_allow_html=True)

            with col2:
                st.markdown("""
                <div class="metric-card" style="text-align: center;">
                    <h3>📊 Total Entries</h3>
                    <h2 style="font-size: 2.5em;">{:,}</h2>
                </div>
                """.format(len(all_data)), unsafe_allow_html=True)

            with col3:
                st.markdown("""
                <div class="metric-card" style="text-align: center;">
                    <h3>🌱 Avg NPA Score</h3>
                    <h2 style="font-size: 2.5em;">{:.1f}</h2>
                </div>
                """.format(all_data['npa_score'].mean()), unsafe_allow_html=True)

            with col4:
                most_common = all_data['impact_level'].mode()[0]
                impact_emoji = {"Low": "🟢", "Medium": "🟡", "High": "🔴"}[most_common]
                st.markdown("""
                <div class="metric-card" style="text-align: center;">
                    <h3>📈 Community Impact</h3>
                    <h2 style="font-size: 2.5em;">{} {}</h2>
                </div>
                """.format(impact_emoji, most_common), unsafe_allow_html=True)

            # Community trend
            st.markdown("### 🌍 Community NPA+ Trend")
            daily_avg = all_data.groupby('date')['npa_score'].mean().reset_index()
            fig = px.line(daily_avg, x='date', y='npa_score', markers=True,
                         title="Community Average NPA+ Score Trend",
                         line_shape='spline', color_discrete_sequence=["#7ba68b"])
            fig.update_traces(line_color="#96b19f", marker_color="#81a78f")
            fig.update_layout(
                plot_bgcolor='rgba(0,0,0,0)',
                paper_bgcolor='rgba(0,0,0,0)',
                font=dict(color='#374151')
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("📊 No community data yet. Be the first to start tracking!")

        # Feature highlights
        st.markdown("### ✨ Why Choose NPA+?")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(16, 185, 129, 0.04) 100%);
                         padding: 20px; border-radius: 15px; border: 1px solid rgba(16, 185, 129, 0.15); text-align: center;">
                <h4 style="color: #059669; margin: 0 0 10px 0;">🧠 AI-Powered Analysis</h4>
                <p style="color: #4b5563; margin: 0; font-size: 0.9em;">
                    Advanced algorithms analyze your patterns and predict future impacts
                </p>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(34, 197, 94, 0.08) 0%, rgba(34, 197, 94, 0.04) 100%);
                         padding: 20px; border-radius: 15px; border: 1px solid rgba(34, 197, 94, 0.15); text-align: center;">
                <h4 style="color: #16a34a; margin: 0 0 10px 0;">🎯 Personalized Goals</h4>
                <p style="color: #4b5563; margin: 0; font-size: 0.9em;">
                    Set achievable targets based on your unique lifestyle and habits
                </p>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown("""
            <div style="background: linear-gradient(135deg, rgba(5, 150, 105, 0.08) 0%, rgba(5, 150, 105, 0.04) 100%);
                         padding: 20px; border-radius: 15px; border: 1px solid rgba(5, 150, 105, 0.15); text-align: center;">
                <h4 style="color: #047857; margin: 0 0 10px 0;">📊 Invisible Impact</h4>
                <p style="color: #4b5563; margin: 0; font-size: 0.9em;">
                    Discover hidden environmental and health effects of daily choices
                </p>
            </div>
            """, unsafe_allow_html=True)

        # Learn more section
        st.markdown("### 📚 Learn More")
        with st.expander("🌱 What is the Nature Payback Analyzer?"):
            st.markdown("""
            The NPA+ is a comprehensive scoring system that evaluates your environmental impact,
            health habits, and lifestyle sustainability. Unlike simple carbon calculators, NPA+
            considers the invisible, cumulative effects of your daily activities on both the planet
            and your personal well-being.
            """)

        with st.expander("⚡ How Does Electricity Impact Work?"):
            st.markdown("""
            Electricity consumption contributes to greenhouse gas emissions through power generation.
            NPA+ considers not just the amount used, but also the time of day and your location's
            energy mix to provide accurate impact assessment.
            """)

        with st.expander("🚗 Transportation & Environmental Impact"):
            st.markdown("""
            Transportation accounts for ~14% of global emissions. Your mode of transport choice
            has a significant impact. Walking, biking, and public transport dramatically reduce
            your environmental footprint compared to personal vehicles.
            """)

        with st.expander("🥗 Food, Health & Sustainability"):
            st.markdown("""
            Your dietary choices affect both your health and the environment. Plant-based meals
            generally have lower environmental impact and can improve your NPA+ health score.
            """)

else:
    with tab1:
        st.markdown('<h2 class="sub-header">🏠 Welcome to Your NPA+ Dashboard</h2>', unsafe_allow_html=True)

        # Enhanced welcome message with animation
        st.markdown("""
        <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(16, 185, 129, 0.04) 100%);
                     padding: 25px; border-radius: 20px; margin: 20px 0; border: 2px solid transparent;
                     border-image: linear-gradient(135deg, rgba(16, 185, 129, 0.2) 0%, rgba(34, 197, 94, 0.2) 100%) 1;
                     text-align: center; animation: slideInUp 0.8s ease-out; position: relative; overflow: hidden;">
            <div style="position: absolute; top: 0; left: -100%; width: 100%; height: 100%;
                        background: linear-gradient(90deg, transparent, rgba(16, 185, 129, 0.05), transparent);
                        animation: shimmer 3s infinite;"></div>
            <h3 style="color: #059669; margin: 0 0 15px 0; position: relative; z-index: 2;">🌱 Track your daily activities and discover your invisible environmental and health impact</h3>
            <p style="color: #4b5563; margin: 0; font-size: 1.1em; line-height: 1.6; position: relative; z-index: 2;">
                Fill out today's details below to get your personalized NPA+ score and actionable insights for a sustainable future.
            </p>
            <div style="margin-top: 15px; position: relative; z-index: 2;">
                <span style="display: inline-block; padding: 8px 16px; background: linear-gradient(135deg, #10b981, #059669);
                            color: white; border-radius: 20px; font-size: 0.9em; font-weight: 600;">✨ AI-Powered Analysis</span>
                <span style="display: inline-block; padding: 8px 16px; background: linear-gradient(135deg, #059669, #047857);
                            color: white; border-radius: 20px; font-size: 0.9em; font-weight: 600; margin-left: 10px;">🎯 Personalized Goals</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Comprehensive input form with better organization
        with st.form("npa_form"):
            st.markdown("### 📝 Daily Activity Tracker")

            # Personal Health Section
            st.markdown("#### 🧍 Personal Health")
            col1, col2, col3 = st.columns(3)
            with col1:
                age = st.number_input("Age", min_value=10, max_value=100, value=25, key="age")
            with col2:
                sleep_hours = st.number_input("Sleep Hours", min_value=0.0, max_value=24.0, step=0.5, value=7.0, key="sleep")
            with col3:
                mood = st.selectbox("Mood Level", ["Happy", "Normal", "Stressed"], key="mood")

            # Digital Lifestyle Section
            st.markdown("#### 📱 Digital Lifestyle")
            col4, col5 = st.columns(2)
            with col4:
                screen_time = st.number_input("Screen Time (hours)", min_value=0.0, max_value=24.0, step=0.5, value=3.0, key="screen")
            with col5:
                st.markdown("*Track your digital consumption*")

            # Environmental Impact Section
            st.markdown("#### 🌍 Environmental Impact")
            col6, col7, col8, col9 = st.columns(4)
            with col6:
                water_usage = st.number_input("Water Usage (liters)", min_value=0.0, step=10.0, value=100.0, key="water")
            with col7:
                electricity_units = st.number_input("Electricity (units)", min_value=0.0, step=1.0, value=8.0, key="electricity")
            with col8:
                plastic_usage = st.selectbox("Plastic Usage", ["low", "medium", "high"], key="plastic")
            with col9:
                waste_generated = st.selectbox("Waste Generated", ["low", "medium", "high"], key="waste")

            # Transportation Section
            st.markdown("#### 🚗 Transportation")
            col10, col11 = st.columns(2)
            with col10:
                travel_distance = st.number_input("Daily Travel Distance (km)", min_value=0.0, step=1.0, value=10.0, key="travel")
            with col11:
                transport_mode = st.selectbox("Mode of Transport", ["walk", "bike", "public", "personal"], key="transport")

            submitted = st.form_submit_button("🔍 Calculate My NPA Impact")

        if submitted:
            # Prepare data for analysis
            daily_data = {
                'age': age,
                'sleep_hours': sleep_hours,
                'mood': mood,
                'screen_time': screen_time,
                'water_usage': water_usage,
                'electricity_units': electricity_units,
                'plastic_usage': plastic_usage,
                'waste_generated': waste_generated,
                'travel_distance': travel_distance,
                'transport_mode': transport_mode
            }

            # Calculate scores
            scores = calculate_npa(daily_data)

            # Get risk predictions
            risks = get_future_risks(st.session_state["user"])

            # Get personalized suggestions
            risk_suggestions = get_suggestions(st.session_state["user"], scores['impact_level'], daily_data)

            # Save to database
            conn = get_connection()
            pd.DataFrame([{
                "username": st.session_state["user"],
                "date": str(date.today()),
                "age": age,
                "sleep_hours": sleep_hours,
                "mood": mood,
                "screen_time": screen_time,
                "water_usage": water_usage,
                "electricity_units": electricity_units,
                "plastic_usage": plastic_usage,
                "waste_generated": waste_generated,
                "travel_distance": travel_distance,
                "transport_mode": transport_mode,
                "npa_score": scores['npa_score'],
                "impact_level": scores['impact_level'],
                "health_score": scores['health_score'],
                "sustainability_score": scores['sustainability_score'],
                "comfort_score": scores['comfort_score'],
                "stress_risk": risks.get('stress_risk', 0),
                "health_risk": risks.get('health_risk', 0),
                "environmental_risk": risks.get('environmental_risk', 0),
                "pattern_notes": ""
            }]).to_sql("daily_data", conn, if_exists="append", index=False)
            conn.close()

            # Display results
            st.markdown("### 🎯 Your NPA Results")
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                color = {"Low": "#73987b", "Medium": "#ffc107", "High": "#dc3545"}[scores['impact_level']]
                st.markdown(f'<div class="metric-card"><h3>🌱 NPA Score</h3><h2 style="color:{color}">{scores["npa_score"]:.2f}</h2><p>{scores["impact_level"]} Impact</p></div>', unsafe_allow_html=True)
            with col2:
                st.markdown(f'<div class="metric-card"><h3>🧠 Health Score</h3><h2>{scores["health_score"]:.2f}/10</h2></div>', unsafe_allow_html=True)
            with col3:
                st.markdown(f'<div class="metric-card"><h3>🌍 Sustainability</h3><h2>{scores["sustainability_score"]:.2f}/10</h2></div>', unsafe_allow_html=True)
            with col4:
                st.markdown(f'<div class="metric-card"><h3>😊 Comfort Score</h3><h2>{scores["comfort_score"]:.2f}/10</h2></div>', unsafe_allow_html=True)

            # Invisible Impact Report
            with st.expander("🔍 Invisible Impact Report"):
                impact_report = get_invisible_impact_report(st.session_state["user"])
                for impact in impact_report['hidden_impacts']:
                    st.markdown(f"• {impact}")

            # Future Risk Alerts
            if any(risks.values()):
                st.markdown("### ⚠️ Future Risk Alerts")
                for alert in risk_suggestions['future_risks']:
                    st.markdown(f'<div class="suggestion-box">{alert}</div>', unsafe_allow_html=True)

            # Personalized Suggestions
            st.markdown("### 💡 Personalized Recommendations")
            tabs = st.tabs(["🌍 Environment", "🧠 Health", "🚶 Lifestyle", "🎯 Priorities"])

            with tabs[0]:
                for s in risk_suggestions['environment']:
                    st.markdown(f'<div class="suggestion-box">{s}</div>', unsafe_allow_html=True)

            with tabs[1]:
                for s in risk_suggestions['health']:
                    st.markdown(f'<div class="suggestion-box">{s}</div>', unsafe_allow_html=True)

            with tabs[2]:
                for s in risk_suggestions['lifestyle']:
                    st.markdown(f'<div class="suggestion-box">{s}</div>', unsafe_allow_html=True)

            with tabs[3]:
                for s in risk_suggestions['priority_actions']:
                    st.markdown(f'<div class="suggestion-box">{s}</div>', unsafe_allow_html=True)

    with tab2:
        st.markdown('<h2 class="sub-header">🎯 NPA+ Sustainability Goals</h2>', unsafe_allow_html=True)

        df = pd.read_sql("SELECT * FROM daily_data WHERE username=? ORDER BY date",
                         get_connection(), params=(st.session_state["user"],))

        if df.empty:
            st.info("🎯 Set goals after tracking some data!")
            st.markdown("""
            ### 🌱 Getting Started with Goals
            1. **Track for a week** to establish your baseline
            2. **Set realistic targets** based on your current scores
            3. **Monitor progress** with our advanced analytics
            4. **Adjust as needed** - sustainability is a journey!

            **💡 Pro Tip:** Start with small, achievable goals like reducing screen time by 1 hour or walking short distances.
            """)
        else:
            # Current baseline
            current_npa = df['npa_score'].mean()
            current_health = df['health_score'].mean()
            current_sustainability = df['sustainability_score'].mean()

            st.markdown("### 📊 Your Current Baseline")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("Average NPA Score", f"{current_npa:.2f}")
            with col2:
                st.metric("Average Health Score", f"{current_health:.2f}/10")
            with col3:
                st.metric("Average Sustainability", f"{current_sustainability:.2f}/10")

            st.markdown("### 🎯 Set Your NPA+ Goals")

            # Goal type selection
            goal_type = st.selectbox(
                "What would you like to focus on?",
                ["Overall NPA Score", "Health Improvement", "Sustainability Boost", "Custom Multi-Goal"]
            )

            if goal_type == "Overall NPA Score":
                col1, col2 = st.columns(2)
                with col1:
                    target_reduction = st.slider("Target NPA Score Reduction (%)", 5, 50, 20)
                    target_npa = current_npa * (1 - target_reduction/100)
                    st.metric("Target NPA Score", f"{target_npa:.2f}")

                with col2:
                    days_to_achieve = st.number_input("Days to Achieve Goal", min_value=7, max_value=365, value=30)
                    st.metric("Goal Date", (date.today() + timedelta(days=days_to_achieve)).strftime("%Y-%m-%d"))

            elif goal_type == "Health Improvement":
                col1, col2 = st.columns(2)
                with col1:
                    target_health = st.slider("Target Health Score", 1.0, 10.0, min(current_health + 1.0, 10.0), 0.5)
                    improvement = target_health - current_health
                    st.metric("Health Improvement", f"+{improvement:.1f} points")

                with col2:
                    days_to_achieve = st.number_input("Days to Achieve Goal", min_value=7, max_value=365, value=30)
                    st.metric("Goal Date", (date.today() + timedelta(days=days_to_achieve)).strftime("%Y-%m-%d"))

            elif goal_type == "Sustainability Boost":
                col1, col2 = st.columns(2)
                with col1:
                    target_sustainability = st.slider("Target Sustainability Score", 1.0, 10.0, min(current_sustainability + 1.0, 10.0), 0.5)
                    improvement = target_sustainability - current_sustainability
                    st.metric("Sustainability Boost", f"+{improvement:.1f} points")

                with col2:
                    days_to_achieve = st.number_input("Days to Achieve Goal", min_value=7, max_value=365, value=30)
                    st.metric("Goal Date", (date.today() + timedelta(days=days_to_achieve)).strftime("%Y-%m-%d"))

            else:  # Custom Multi-Goal
                st.markdown("#### 🎯 Multi-Target Goals")
                col1, col2, col3 = st.columns(3)
                with col1:
                    npi_reduction = st.slider("NPA Reduction (%)", 0, 30, 10)
                with col2:
                    health_target = st.slider("Health Target", current_health, 10.0, min(current_health + 0.5, 10.0), 0.5)
                with col3:
                    sustainability_target = st.slider("Sustainability Target", current_sustainability, 10.0, min(current_sustainability + 0.5, 10.0), 0.5)

                days_to_achieve = st.number_input("Days to Achieve All Goals", min_value=7, max_value=365, value=30)
                st.metric("Goal Date", (date.today() + timedelta(days=days_to_achieve)).strftime("%Y-%m-%d"))

            # Save goal button
            if st.button("💾 Save Goal", type="primary"):
                st.success("🎯 Goal saved successfully! Track your progress in the Analytics tab.")
                st.balloons()

            # Progress visualization
            st.markdown("### 📈 Goal Progress Tracking")
            if len(df) >= 7:  # Need at least a week of data
                recent_avg = df.tail(7)['npa_score'].mean()
                progress = max(0, min(100, (current_npa - recent_avg) / current_npa * 100))
                st.progress(progress/100)
                st.markdown(f"**Weekly Progress: {progress:.1f}%** improvement in NPA score")
            else:
                st.info("📊 Need at least 7 days of data to show progress tracking")

            # Actionable recommendations
            st.markdown("### 💡 Goal Achievement Strategies")

            if goal_type == "Overall NPA Score":
                st.markdown("""
                **🎯 Quick Wins for NPA Reduction:**
                - Switch to walking/biking for distances under 2km
                - Reduce shower time by 2-3 minutes daily
                - Unplug electronics when not in use
                - Choose public transport over personal vehicle
                """)

            elif goal_type == "Health Improvement":
                st.markdown("""
                **🧠 Health Boost Strategies:**
                - Aim for 7-8 hours of sleep nightly
                - Take screen breaks every 45 minutes
                - Practice 10 minutes of daily meditation
                - Walk 30 minutes daily for stress relief
                """)

            elif goal_type == "Sustainability Boost":
                st.markdown("""
                **🌍 Sustainability Strategies:**
                - Start composting organic waste
                - Use reusable bags and containers
                - Plant native species in your garden
                - Support local, sustainable businesses
                """)

            else:  # Multi-Goal
                st.markdown("""
                **🎯 Balanced Approach Strategies:**
                - **Environment:** Small daily changes compound over time
                - **Health:** Build sustainable habits gradually
                - **Wellness:** Focus on one area per week for best results
                """)

            # What-if calculator for NPA+ factors
            st.markdown("### 🔮 NPA+ Impact Calculator")
            st.markdown("See how specific changes affect your scores:")

            # Environmental Changes Section
            st.markdown("#### 🌍 Environmental Changes")
            env_col1, env_col2, env_col3, env_col4 = st.columns(4)

            with env_col1:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(16, 185, 129, 0.04) 100%);
                             padding: 15px; border-radius: 12px; border: 1px solid rgba(16, 185, 129, 0.15);
                             text-align: center; margin-bottom: 10px;">
                    <div style="font-size: 1.5em; margin-bottom: 5px;">⚡</div>
                    <div style="font-size: 0.8em; color: #6b7280; margin-bottom: 8px;">Electricity</div>
                </div>
                """, unsafe_allow_html=True)
                reduce_electricity = st.slider("Reduce usage (%)", 0, 50, 0, key="elec_slider")

            with env_col2:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(34, 197, 94, 0.08) 0%, rgba(34, 197, 94, 0.04) 100%);
                             padding: 15px; border-radius: 12px; border: 1px solid rgba(34, 197, 94, 0.15);
                             text-align: center; margin-bottom: 10px;">
                    <div style="font-size: 1.5em; margin-bottom: 5px;">💧</div>
                    <div style="font-size: 0.8em; color: #6b7280; margin-bottom: 8px;">Water</div>
                </div>
                """, unsafe_allow_html=True)
                reduce_water = st.slider("Reduce usage (%)", 0, 50, 0, key="water_slider")

            with env_col3:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(5, 150, 105, 0.08) 0%, rgba(5, 150, 105, 0.04) 100%);
                             padding: 15px; border-radius: 12px; border: 1px solid rgba(5, 150, 105, 0.15);
                             text-align: center; margin-bottom: 10px;">
                    <div style="font-size: 1.5em; margin-bottom: 5px;">🚗</div>
                    <div style="font-size: 0.8em; color: #6b7280; margin-bottom: 8px;">Transport</div>
                </div>
                """, unsafe_allow_html=True)
                better_transport = st.selectbox("Change mode", ["Keep current", "More walking", "More biking", "More public transport"], key="transport_select")

            with env_col4:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(16, 185, 129, 0.04) 100%);
                             padding: 15px; border-radius: 12px; border: 1px solid rgba(16, 185, 129, 0.15);
                             text-align: center; margin-bottom: 10px;">
                    <div style="font-size: 1.5em; margin-bottom: 5px;">🗑️</div>
                    <div style="font-size: 0.8em; color: #6b7280; margin-bottom: 8px;">Waste</div>
                </div>
                """, unsafe_allow_html=True)
                reduce_waste = st.selectbox("Reduce waste", ["Keep current", "Reduce to low", "Reduce to minimal"], key="waste_select")

            # Health & Lifestyle Changes Section
            st.markdown("#### 🧠 Health & Lifestyle Changes")
            health_col1, health_col2, health_col3, health_col4 = st.columns(4)

            with health_col1:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(251, 191, 36, 0.08) 0%, rgba(251, 191, 36, 0.04) 100%);
                             padding: 15px; border-radius: 12px; border: 1px solid rgba(251, 191, 36, 0.15);
                             text-align: center; margin-bottom: 10px;">
                    <div style="font-size: 1.5em; margin-bottom: 5px;">😴</div>
                    <div style="font-size: 0.8em; color: #6b7280; margin-bottom: 8px;">Sleep</div>
                </div>
                """, unsafe_allow_html=True)
                improve_sleep = st.slider("Add hours", 0.0, 3.0, 0.0, 0.5, key="sleep_slider")

            with health_col2:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(239, 68, 68, 0.08) 0%, rgba(239, 68, 68, 0.04) 100%);
                             padding: 15px; border-radius: 12px; border: 1px solid rgba(239, 68, 68, 0.15);
                             text-align: center; margin-bottom: 10px;">
                    <div style="font-size: 1.5em; margin-bottom: 5px;">📱</div>
                    <div style="font-size: 0.8em; color: #6b7280; margin-bottom: 8px;">Screen Time</div>
                </div>
                """, unsafe_allow_html=True)
                reduce_screen = st.slider("Reduce hours", 0.0, 4.0, 0.0, 0.5, key="screen_slider")

            with health_col3:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(168, 85, 247, 0.08) 0%, rgba(168, 85, 247, 0.04) 100%);
                             padding: 15px; border-radius: 12px; border: 1px solid rgba(168, 85, 247, 0.15);
                             text-align: center; margin-bottom: 10px;">
                    <div style="font-size: 1.5em; margin-bottom: 5px;">😊</div>
                    <div style="font-size: 0.8em; color: #6b7280; margin-bottom: 8px;">Mood</div>
                </div>
                """, unsafe_allow_html=True)
                improve_mood = st.selectbox("Improve mood", ["Keep current", "More positive days", "Reduce stress days"], key="mood_select")

            with health_col4:
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.08) 0%, rgba(16, 185, 129, 0.04) 100%);
                             padding: 15px; border-radius: 12px; border: 1px solid rgba(16, 185, 129, 0.15);
                             text-align: center; margin-bottom: 10px;">
                    <div style="font-size: 1.5em; margin-bottom: 5px;">♻️</div>
                    <div style="font-size: 0.8em; color: #6b7280; margin-bottom: 8px;">Plastic</div>
                </div>
                """, unsafe_allow_html=True)
                reduce_plastic = st.selectbox("Reduce plastic", ["Keep current", "Reduce to low", "Reduce to minimal"], key="plastic_select")

            # Calculate button with better styling
            st.markdown("---")
            col_calc1, col_calc2, col_calc3 = st.columns([1, 2, 1])
            with col_calc2:
                calculate_button = st.button("🔍 Calculate Potential NPA+ Impact", type="primary", use_container_width=True)

            if calculate_button:
                # Get latest data as baseline
                latest = df.iloc[-1].to_dict() if not df.empty else {
                    'electricity_units': 8, 'water_usage': 100, 'travel_distance': 10,
                    'plastic_usage': 'medium', 'waste_generated': 'medium',
                    'sleep_hours': 7, 'screen_time': 3, 'mood': 'Normal'
                }

                # Apply changes
                modified_data = latest.copy()

                # Environmental changes
                modified_data['electricity_units'] *= (1 - reduce_electricity/100)
                modified_data['water_usage'] *= (1 - reduce_water/100)

                if better_transport == "More walking":
                    modified_data['travel_distance'] *= 0.7
                    modified_data['transport_mode'] = 'walk'
                elif better_transport == "More biking":
                    modified_data['travel_distance'] *= 0.8
                    modified_data['transport_mode'] = 'bike'
                elif better_transport == "More public transport":
                    modified_data['travel_distance'] *= 0.9
                    modified_data['transport_mode'] = 'public'

                if reduce_plastic == "Reduce to low":
                    modified_data['plastic_usage'] = 'low'
                elif reduce_plastic == "Reduce to minimal":
                    modified_data['plastic_usage'] = 'low'

                if reduce_waste == "Reduce to low":
                    modified_data['waste_generated'] = 'low'
                elif reduce_waste == "Reduce to minimal":
                    modified_data['waste_generated'] = 'low'

                # Health changes
                modified_data['sleep_hours'] = min(12, latest.get('sleep_hours', 7) + improve_sleep)
                modified_data['screen_time'] = max(0, latest.get('screen_time', 3) - reduce_screen)

                if improve_mood == "More positive days":
                    modified_data['mood'] = 'Happy'
                elif improve_mood == "Reduce stress days":
                    modified_data['mood'] = 'Normal'

                # Calculate new scores
                new_scores = calculate_npa(modified_data)

                # Show comparison with enhanced styling
                st.markdown("### 📊 Impact Comparison")

                # Results container
                st.markdown("""
                <div style="background: linear-gradient(135deg, rgba(255, 255, 255, 0.95) 0%, rgba(255, 255, 255, 0.9) 100%);
                             padding: 25px; border-radius: 15px; border: 1px solid rgba(16, 185, 129, 0.15);
                             margin: 20px 0; box-shadow: 0 4px 12px rgba(16, 185, 129, 0.08);">
                """, unsafe_allow_html=True)

                col1, col2, col3 = st.columns(3)
                with col1:
                    npa_change = new_scores['npa_score'] - latest.get('npa_score', current_npa)
                    delta_color = "inverse" if npa_change < 0 else "normal"
                    st.metric("NPA Score Change", f"{npa_change:+.2f}", delta=f"{npa_change:+.2f}", delta_color=delta_color)

                with col2:
                    health_change = new_scores['health_score'] - latest.get('health_score', current_health)
                    delta_color = "normal" if health_change > 0 else "inverse"
                    st.metric("Health Score Change", f"{health_change:+.2f}", delta=f"{health_change:+.2f}", delta_color=delta_color)

                with col3:
                    sustain_change = new_scores['sustainability_score'] - latest.get('sustainability_score', current_sustainability)
                    delta_color = "normal" if sustain_change > 0 else "inverse"
                    st.metric("Sustainability Change", f"{sustain_change:+.2f}", delta=f"{sustain_change:+.2f}", delta_color=delta_color)

                st.markdown("</div>", unsafe_allow_html=True)

                # Feedback message
                if npa_change < 0 or health_change > 0 or sustain_change > 0:
                    st.success("🎉 Excellent choices! These changes will significantly improve your NPA+ scores.")
                    st.markdown("""
                    <div style="background: linear-gradient(135deg, rgba(16, 185, 129, 0.1) 0%, rgba(16, 185, 129, 0.05) 100%);
                                 padding: 15px; border-radius: 10px; border-left: 4px solid #10b981; margin: 15px 0;">
                        <strong>💡 Impact Summary:</strong> Your selected changes could reduce your environmental impact while improving your health and sustainability scores.
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.info("💡 Consider adjusting your targets for better impact.")
                    st.markdown("""
                    <div style="background: linear-gradient(135deg, rgba(251, 191, 36, 0.1) 0%, rgba(251, 191, 36, 0.05) 100%);
                                 padding: 15px; border-radius: 10px; border-left: 4px solid #f59e0b; margin: 15px 0;">
                        <strong>💭 Suggestion:</strong> Try increasing the reduction percentages or selecting more impactful changes to see positive results.
                    </div>
                    """, unsafe_allow_html=True)

    with tab3:
        st.markdown('<h2 class="sub-header">📈 Advanced NPA Analytics</h2>', unsafe_allow_html=True)

        # Load user data
        df = pd.read_sql("SELECT * FROM daily_data WHERE username=? ORDER BY date",
                         get_connection(), params=(st.session_state["user"],))

        if df.empty:
            st.info("📊 No data available yet. Start tracking to see your advanced analytics!")
        else:
            # Summary stats
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("📅 Days Tracked", len(df))
            with col2:
                st.metric("📊 Avg NPA Score", f"{df['npa_score'].mean():.2f}")
            with col3:
                st.metric("🏆 Best NPA Score", f"{df['npa_score'].min():.2f}")
            with col4:
                st.metric("🧠 Avg Health Score", f"{df['health_score'].mean():.2f}/10")

            # Advanced Analytics Tabs
            tab_a, tab_b, tab_c, tab_d, tab_e = st.tabs(["📊 Score Trends", "🔍 Pattern Analysis", "📈 Cumulative Impact", "🎯 Lifestyle Summary", "📋 Raw Data"])

            with tab_a:
                st.markdown("#### Score Trends Over Time")
                col1, col2 = st.columns(2)
                with col1:
                    # NPA Score Trend
                    fig = px.line(df, x="date", y="npa_score", markers=True,
                                title="NPA Score Trend", line_shape='spline')
                    fig.update_traces(line_color="#816576", marker_color="#815B78")
                    st.plotly_chart(fig, use_container_width=True)

                with col2:
                    # Health vs Sustainability
                    fig = px.scatter(df, x="health_score", y="sustainability_score",
                                   color="impact_level", title="Health vs Sustainability Balance")
                    st.plotly_chart(fig, use_container_width=True)

            with tab_b:
                st.markdown("#### Pattern Detection & Analysis")
                patterns = get_patterns(st.session_state["user"])

                if patterns:
                    col1, col2 = st.columns(2)
                    with col1:
                        st.markdown("##### Daily Patterns")
                        if 'avg_sleep' in patterns:
                            st.metric("Average Sleep", f"{patterns['avg_sleep']} hours")
                        if 'avg_screen_time' in patterns:
                            st.metric("Average Screen Time", f"{patterns['avg_screen_time']} hours")
                        if 'avg_electricity' in patterns:
                            st.metric("Average Electricity", f"{patterns['avg_electricity']} units")

                    with col2:
                        st.markdown("##### Mood Distribution")
                        if 'mood_distribution' in patterns:
                            mood_df = pd.DataFrame(list(patterns['mood_distribution'].items()),
                                                 columns=['Mood', 'Days'])
                            fig = px.pie(mood_df, values='Days', names='Mood',
                                       title="Your Mood Patterns")
                            st.plotly_chart(fig, use_container_width=True)

                    # Cross-impact analysis
                    if 'cross_impacts' in patterns and patterns['cross_impacts']:
                        st.markdown("##### Cross-Impact Insights")
                        for impact, description in patterns['cross_impacts'].items():
                            st.info(f"🔗 {description}")
                else:
                    st.info("Need more data for pattern analysis")

            with tab_c:
                st.markdown("#### Cumulative Impact Analysis")
                cumulative = get_cumulative_impact(st.session_state["user"])

                for period, data in cumulative.items():
                    with st.expander(f"📊 {period.replace('_', ' ').title()} Analysis"):
                        col1, col2, col3 = st.columns(3)
                        with col1:
                            st.metric("Average NPA Score", f"{data.get('avg_npa_score', 0):.2f}")
                        with col2:
                            st.metric("Total Entries", data.get('total_entries', 0))
                        with col3:
                            trend = data.get('trend', 'stable')
                            trend_icon = {"improving": "📈", "worsening": "📉", "stable": "➡️"}[trend]
                            st.metric("Trend", f"{trend_icon} {trend.title()}")

                        if 'most_impactful_factor' in data:
                            st.info(f"🎯 Most Impactful Factor: {data['most_impactful_factor']}")

            with tab_d:
                st.markdown("#### Lifestyle Impact Summary")
                summary = get_lifestyle_impact_summary(st.session_state["user"])

                col1, col2 = st.columns(2)
                with col1:
                    st.markdown("##### Most Harmful Habit")
                    st.error(f"⚠️ {summary['most_harmful_habit']}")

                    st.markdown("##### Habit Weaknesses")
                    for weakness in summary['habit_weaknesses']:
                        st.markdown(f"• {weakness}")

                with col2:
                    st.markdown("##### Most Beneficial Habit")
                    st.success(f"✅ {summary['most_beneficial_habit']}")

                    st.markdown("##### Habit Strengths")
                    for strength in summary['habit_strengths']:
                        st.markdown(f"• {strength}")

            with tab_e:
                st.dataframe(df.drop(columns=['id', 'username']), use_container_width=True)
                # Export
                csv = df.drop(columns=['id', 'username']).to_csv(index=False)
                st.download_button(
                    label="📥 📊 Download Your NPA Data",
                    data=csv,
                    file_name=f"npa_data_{st.session_state['user']}_{date.today()}.csv",
                    mime="text/csv"
                )

    with tab4:
        st.markdown('<h2 class="sub-header">🌍 Community Hub</h2>', unsafe_allow_html=True)

        # Leaderboard
        st.markdown("### 🏆 Leaderboard - Lowest Average Footprint")
        all_users = pd.read_sql("SELECT username, AVG(npa_score) as avg_score FROM daily_data GROUP BY username ORDER BY avg_score ASC LIMIT 10", get_connection())
        if not all_users.empty:
            st.dataframe(all_users.style.format({"avg_score": "{:.2f}"}), use_container_width=True)
        else:
            st.info("No data yet. Be the first!")

        # Community challenges
        st.markdown("### 🎯 Active Challenges")
        challenges = [
            {"name": "Zero Waste Week", "description": "Minimize waste for 7 days", "participants": 15},
            {"name": "Plant-Based Month", "description": "Try meat-free meals", "participants": 23},
            {"name": "Bike to Work", "description": "Use bike instead of car", "participants": 8}
        ]
        for challenge in challenges:
            st.markdown(f"**{challenge['name']}**: {challenge['description']} - {challenge['participants']} participants")

        # Join challenge
        selected_challenge = st.selectbox("Join a Challenge", [c['name'] for c in challenges])
        if st.button("🚀 Join Challenge"):
            st.success(f"Joined {selected_challenge}! Track your progress in your profile.")

    with tab5:
        st.markdown('<h2 class="sub-header">👤 Your Profile</h2>', unsafe_allow_html=True)

        df = pd.read_sql("SELECT * FROM daily_data WHERE username=?",
                         get_connection(), params=(st.session_state["user"],))

        if not df.empty:
            st.markdown("### 📊 Your Statistics")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("🌍 Total Footprint", f"{df['npa_score'].sum():.2f} kg CO₂")
                st.metric("📅 Days Active", df['date'].nunique())
            with col2:
                st.metric("📊 Average Impact", df['impact_level'].mode()[0])
                st.metric("🏆 Best Performance", f"{df['npa_score'].min():.2f} kg CO₂")
            with col3:
                improvement = (df.iloc[0]['npa_score'] - df.iloc[-1]['npa_score']) / df.iloc[0]['npa_score'] * 100 if len(df) > 1 else 0
                st.metric("📈 Improvement", f"{improvement:.1f}%")

            # Achievements
            st.markdown("### 🏆 Achievements")
            achievements = []
            if len(df) >= 7:
                achievements.append("📅 Week Warrior - Tracked for 7 days!")
            if df['npa_score'].min() < 5:
                achievements.append("🌱 Green Champion - Achieved <5 kg CO₂!")
            if df['impact_level'].value_counts().get('Low', 0) > df['impact_level'].value_counts().get('High', 0):
                achievements.append("🎯 Impact Master - Mostly low impact days!")

            if achievements:
                for ach in achievements:
                    st.markdown(f'<div class="achievement-badge">{ach}</div>', unsafe_allow_html=True)
            else:
                st.info("Keep tracking to unlock achievements!")

        # Community comparison
        st.markdown("### 🌍 Community Insights")
        all_data = pd.read_sql("SELECT npa_score, impact_level FROM daily_data", get_connection())
        if not all_data.empty:
            avg_community = all_data['npa_score'].mean()
            your_avg = df['npa_score'].mean() if not df.empty else 0
            st.metric("Community Average", f"{avg_community:.2f} kg CO₂")
            if your_avg < avg_community:
                st.success("🌟 You're doing better than the community average!")
            else:
                st.info("💪 There's room for improvement. Check your suggestions!")

    with tab6:
        st.markdown('<h2 class="sub-header">🚪 Logout</h2>', unsafe_allow_html=True)
        if st.button("🚪 Confirm Logout"):
            del st.session_state["user"]
            st.success("👋 Logged out successfully!")
            st.rerun()

# Footer
st.markdown("""
<div class="footer">
    <p>🌱 Made with ❤️ for a sustainable future | Data is stored locally for privacy</p>
    <p><small>Remember: Every small action counts towards a greener planet!</small></p>
</div>
""", unsafe_allow_html=True)

