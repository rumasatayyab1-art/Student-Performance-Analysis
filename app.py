

import streamlit as st
import pandas as pd
import io
import numpy as np
import altair as alt
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
import sqlite3, hashlib, hmac, os

# ============================================================
# STUDENT PERFORMANCE ANALYTICS - PREMIUM DIGITAL EXPERIENCE
# Existing CSV backend only | No machine learning
# ============================================================
st.set_page_config(page_title="Student Performance Analysis", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")
BASE = Path(__file__).resolve().parent
MAIN_CSV = "Final_Student_Performance_Analysis.csv"

# -------------------- PREMIUM UI --------------------
st.markdown("""
<style>
:root{--navy:#193b86;--blue:#347bd5;--sky:#63a8ff;--ink:#17233d;--muted:#71809a;--line:#e3e9f2;}
html,body,[class*="css"]{font-family:'DM Sans',sans-serif;color:var(--ink);}
.stApp{background:#f5f7fb;color:var(--ink);}
.block-container{padding-top:1.5rem;padding-bottom:2.8rem;max-width:1480px;}
[data-testid="stHeader"]{background:rgba(245,247,251,.88);}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#17377d 0%,#2457ad 58%,#347bd5 100%);border-right:1px solid #ffffff20;}
[data-testid="stSidebar"] *{color:#f7f9ff!important;}
[data-testid="stSidebar"] [data-testid="stExpander"]{background:#17377d!important;border:1px solid #ffffff35!important;border-radius:11px!important;}
[data-testid="stSidebar"] [data-testid="stExpander"] summary,
[data-testid="stSidebar"] [data-testid="stExpander"] summary *{background:#1b418e!important;color:#ffffff!important;}
[data-testid="stSidebar"] [data-testid="stExpander"] summary:hover,
[data-testid="stSidebar"] [data-testid="stExpander"] summary:hover *{background:#2858b5!important;color:#ffffff!important;}
[data-testid="stSidebar"] [data-testid="stExpanderDetails"]{background:#17377d!important;}
[data-testid="stSidebar"] [data-testid="stExpander"] input{color:#17233d!important;-webkit-text-fill-color:#17233d!important;background:#ffffff!important;}
[data-testid="stSidebar"] [data-testid="stExpander"] input::placeholder{color:#71809a!important;-webkit-text-fill-color:#71809a!important;}
[data-testid="stSidebar"] [data-testid="stRadio"] label{padding:9px 11px;border-radius:11px;margin:2px 0;font-weight:600;}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover{background:#ffffff20;}
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"]{gap:3px;}
.hero{padding:30px 34px;border-radius:22px;background:linear-gradient(112deg,#1d3d91 0%,#3478d0 58%,#63a8ff 100%);color:#fff;box-shadow:0 14px 34px #244b8b20;margin-bottom:22px;position:relative;overflow:hidden;}
.hero:after{content:"";position:absolute;width:210px;height:210px;border:1px solid #ffffff28;border-radius:50%;right:-55px;top:-85px;box-shadow:0 0 0 24px #ffffff0b,0 0 0 48px #ffffff08;}
.hero h1{font-family:'Manrope',sans-serif;color:#fff;font-size:32px;font-weight:800;margin:0;letter-spacing:-.7px;position:relative;z-index:1;}
.hero p{color:#e8f1ff;font-size:15px;margin:9px 0 0;position:relative;z-index:1;}
.eyebrow{font-size:10px;letter-spacing:2px;text-transform:uppercase;color:#d5e6ff;font-weight:800;margin-bottom:9px;position:relative;z-index:1;}
.section-head{font-family:'Manrope',sans-serif;color:#1e2d4a;font-weight:800;font-size:21px;margin:20px 0 5px;}
.helper{color:#71809a;font-size:13px;margin-bottom:12px;}
div[data-testid="stMetric"]{background:linear-gradient(135deg,#214b9c,#438fe5);border:1px solid #3977c9;padding:17px 18px;border-radius:17px;box-shadow:0 9px 22px #263c6520;min-height:104px;}
div[data-testid="stMetric"] [data-testid="stMetricLabel"] p{color:#eaf3ff!important;font-weight:700!important;}
div[data-testid="stMetric"] [data-testid="stMetricValue"]{color:#fff!important;font-family:'Manrope',sans-serif;font-weight:800;}
div[data-testid="stMetric"] [data-testid="stMetricDelta"]{color:#e8f4ff!important;}
div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(2) div[data-testid="stMetric"]{background:linear-gradient(135deg,#087f8c,#20b8c5);border-color:#159eaa;}
div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(3) div[data-testid="stMetric"]{background:linear-gradient(135deg,#6842b8,#9a79eb);border-color:#8060d2;}
div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(4) div[data-testid="stMetric"]{background:linear-gradient(135deg,#d97706,#ffb020);border-color:#e79a19;}
div[data-testid="stMetricLabel"] p{color:#71809a!important;font-weight:600;}
div[data-testid="stMetricValue"]{color:#213d78!important;font-family:'Manrope',sans-serif;font-weight:800;}
div[data-testid="stVerticalBlockBorderWrapper"]{border-radius:17px!important;border-color:#e4eaf3!important;background:#fff;}
.stButton>button,.stDownloadButton>button,[data-testid="stFormSubmitButton"] button{border-radius:11px;border:0;background:linear-gradient(100deg,#214b9c,#438fe5);color:#fff;font-weight:700;padding:.58rem 1rem;min-height:42px;box-shadow:0 5px 13px #2859a51c;transition:.18s ease;}
.stButton>button:hover,.stDownloadButton>button:hover,[data-testid="stFormSubmitButton"] button:hover{background:linear-gradient(100deg,#173b83,#317bd0);color:#fff;transform:translateY(-1px);}
.stTextInput input,.stNumberInput input,.stSelectbox div[data-baseweb="select"]>div,.stMultiSelect div[data-baseweb="select"]>div{border-radius:10px!important;border-color:#dce4f0!important;background:#fff;}
[data-testid="stDataFrame"]{border:1px solid #e3e9f2;border-radius:13px;overflow:hidden;background:#fff;}
hr{border-color:#e2e8f2;}
.small-note{padding:12px 15px;border-radius:12px;background:#edf4ff;border:1px solid #d8e8ff;color:#34527e;font-size:13px;margin:10px 0 18px;}
.auth-photo{background:linear-gradient(180deg,#0c1c3866 0%,#0b1a38c8 100%),url('https://images.unsplash.com/photo-1434030216411-0b793f4b4173?auto=format&fit=crop&w=900&q=60') center/cover,linear-gradient(145deg,#132c63 0%,#214b9c 55%,#3478d0 100%);display:flex;flex-direction:column;justify-content:flex-end;padding:42px;color:#fff;min-height:590px;border-radius:24px;box-shadow:0 22px 55px #1d4b8b20;position:relative;overflow:hidden;}
.auth-photo:before{content:"";position:absolute;inset:18px;border:1px solid #ffffff35;border-radius:17px;pointer-events:none;}
.auth-photo h2{font-family:'Manrope',sans-serif;color:#fff;font-size:35px;line-height:1.15;margin:0 0 13px;position:relative;}
.auth-photo p{color:#f0f5ff;font-size:14px;line-height:1.75;max-width:390px;position:relative;}
.auth-panel{padding:34px 30px 26px;background:#fff;border:1px solid #e2eaf6;border-radius:22px;box-shadow:0 18px 48px #1d3c7020;margin-top:12px;}
.auth-panel h1{font-family:'Manrope',sans-serif;color:#1d3567;font-size:30px;font-weight:800;}
.auth-panel [data-testid="stFormSubmitButton"] button{min-height:47px;font-size:14px;}
.auth-panel input{border-radius:10px;}
@media(max-width:800px){.auth-photo{min-height:260px;padding:25px}.auth-photo h2{font-size:27px}.auth-panel{padding:25px 20px;margin-top:0}.hero{padding:24px}.hero h1{font-size:26px}}
</style>
""", unsafe_allow_html=True)
sns.set_theme(style="whitegrid", context="notebook", font_scale=0.95)

# -------------------- DATA --------------------
@st.cache_data(show_spinner="Loading your existing analysis files...")
def load_csv(filename):
    path = BASE / filename
    if not path.exists():
        return None
    try:
        return pd.read_csv(path)
    except Exception:
        return None

@st.cache_data(show_spinner=False)
def as_text(data):
    return data.astype(str)

df = load_csv(MAIN_CSV)
if df is None or df.empty:
    st.error(f"Cannot find {MAIN_CSV}. Keep it in the same folder as this app.py file.")
    st.stop()

attendance_summary = load_csv("Attendance_Analysis.csv")
study_summary = load_csv("Study_Hours_Analysis.csv")
stat_summary = load_csv("Statistical_Analysis.csv")
insights_df = load_csv("Student_Performance_Insights.csv")
numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
category_cols = df.select_dtypes(include=["object", "category", "bool"]).columns.tolist()
score_col = "Exam_Score" if "Exam_Score" in df.columns else (numeric_cols[-1] if numeric_cols else None)

# The source data has no student names or official IDs; use a transparent row reference.
if "Record_Number" not in df.columns:
    df.insert(0, "Record_Number", np.arange(1, len(df) + 1))
numeric_cols = [c for c in numeric_cols if c != "Record_Number"]

# Local demo authentication: salted PBKDF2 password hashes stored in SQLite.
import stat, shutil
AUTH_DB = BASE / "student_dashboard_users.db"
def _ensure_writable_db():
    global AUTH_DB
    try:
        if AUTH_DB.exists():
            os.chmod(AUTH_DB, stat.S_IWRITE | stat.S_IREAD)
        with sqlite3.connect(AUTH_DB) as test_con:
            test_con.execute("PRAGMA user_version = 0")
    except Exception:
        fallback_dir = Path.home() / ".student_dashboard_auth"
        fallback_dir.mkdir(parents=True, exist_ok=True)
        fallback_db = fallback_dir / "student_dashboard_users.db"
        if AUTH_DB.exists() and not fallback_db.exists():
            shutil.copy2(AUTH_DB, fallback_db)
            os.chmod(fallback_db, stat.S_IWRITE | stat.S_IREAD)
        AUTH_DB = fallback_db
_ensure_writable_db()
def db_connect(): return sqlite3.connect(AUTH_DB)
def password_hash(password, salt=None):
    salt = salt or os.urandom(16)
    return salt.hex(), hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 180000).hex()
def init_auth_db():
    with db_connect() as con:
        con.execute("CREATE TABLE IF NOT EXISTS users(username TEXT PRIMARY KEY,salt TEXT NOT NULL,password_hash TEXT NOT NULL,role TEXT NOT NULL,record_number INTEGER)")
def user_count(role):
    with db_connect() as con: return con.execute("SELECT COUNT(*) FROM users WHERE role=?",(role,)).fetchone()[0]
def create_user(username,password,role,record_number=None):
    salt,digest=password_hash(password)
    with db_connect() as con: con.execute("INSERT INTO users VALUES(?,?,?,?,?)",(username.strip().lower(),salt,digest,role,record_number))
def authenticate(username,password):
    with db_connect() as con: row=con.execute("SELECT username,salt,password_hash,role,record_number FROM users WHERE username=?",(username.strip().lower(),)).fetchone()
    if not row: return None
    _,digest=password_hash(password,bytes.fromhex(row[1]))
    return {"username":row[0],"role":row[3],"record_number":row[4]} if hmac.compare_digest(digest,row[2]) else None
def update_password(username,password):
    salt,digest=password_hash(password)
    with db_connect() as con: con.execute("UPDATE users SET salt=?,password_hash=? WHERE username=?",(salt,digest,username))
def update_username(old_username, new_username):
    clean_new = new_username.strip().lower()
    if not clean_new:
        return False, "Username cannot be empty."
    if " " in clean_new:
        return False, "Username cannot contain spaces."
    with db_connect() as con:
        exists = con.execute("SELECT 1 FROM users WHERE username=?", (clean_new,)).fetchone()
        if exists:
            return False, "This username is already taken. Please choose another."
        con.execute("UPDATE users SET username=? WHERE username=?", (clean_new, old_username))
    return True, clean_new
def record_is_assigned(record_number):
    with db_connect() as con: return con.execute("SELECT 1 FROM users WHERE role='student' AND record_number=? LIMIT 1",(int(record_number),)).fetchone() is not None
def list_student_accounts():
    with db_connect() as con:
        return con.execute("SELECT username, record_number FROM users WHERE role='student' ORDER BY username ASC").fetchall()
def delete_student_account(username):
    clean_u = username.strip().lower()
    with db_connect() as con:
        cur = con.execute("DELETE FROM users WHERE username=? AND role='student'", (clean_u,))
        return cur.rowcount > 0
def risk_assessment(data):
    out=data.copy(); points=pd.Series(0,index=out.index,dtype="int64"); reasons=pd.Series("",index=out.index,dtype="object")
    rules=[("Exam_Score",50,2,"Current exam score below 50"),("Previous_Scores",50,1,"Previous score below 50"),("Attendance",70,2,"Attendance below 70%"),("Hours_Studied",10,1,"Study hours below 10")]
    for col,limit,weight,label in rules:
        if col in out:
            mask=pd.to_numeric(out[col],errors="coerce").lt(limit).fillna(False); points.loc[mask]+=weight
            reasons.loc[mask]=reasons.loc[mask].apply(lambda x:(x+"; " if x else "")+label)
    if "Tutoring_Sessions" in out and "Exam_Score" in out:
        mask=pd.to_numeric(out["Tutoring_Sessions"],errors="coerce").eq(0).fillna(False)&pd.to_numeric(out["Exam_Score"],errors="coerce").lt(60).fillna(False)
        points.loc[mask]+=1; reasons.loc[mask]=reasons.loc[mask].apply(lambda x:(x+"; " if x else "")+"No tutoring sessions with exam score below 60")
    out["Risk_Points"]=points; out["Academic_Risk"]=np.select([points>=4,points>=2],["High","Medium"],default="Low")
    out["Risk_Indicators"]=reasons.replace("","No selected warning indicators")
    return out
@st.cache_data(show_spinner=False)
def risk_assessment_cached(data):
    return risk_assessment(data)
_fragment = getattr(st, "fragment", None) or getattr(st, "experimental_fragment", None) or (lambda f: f)
init_auth_db()

# -------------------- HELPERS --------------------
class ChartInputError(Exception):
    """Raised when the selected columns do not suit the chosen chart type."""

def hero(title, subtitle, icon="✨"):
    st.markdown(f'<div class="hero"><div class="eyebrow">{icon} STUDENT DATA • INSIGHT • DISCOVERY</div><h1>{title}</h1><p>{subtitle}</p></div>', unsafe_allow_html=True)
def section(title, note=None):
    st.markdown(f'<div class="section-head">{title}</div>', unsafe_allow_html=True)
    if note: st.markdown(f'<div class="helper">{note}</div>', unsafe_allow_html=True)
def _fig_to_png(fig):
    fig.tight_layout()
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=110, bbox_inches="tight")   # light image = faster page
    plt.close(fig)
    return buf.getvalue()
def _show_png(png):
    try:
        st.image(png, use_container_width=True)
    except TypeError:                      # older Streamlit versions
        st.image(png, use_column_width=True)
def draw(fig):
    _show_png(_fig_to_png(fig))
def metric_strip(data):
    cols = st.columns(4)
    cols[0].metric("👩‍🎓 Records", f"{len(data):,}")
    if score_col and len(data):
        s = data[score_col].dropna()
        cols[1].metric("📘 Average score", f"{s.mean():.2f}" if len(s) else "—")
        cols[2].metric("🏆 Highest score", f"{s.max():.2f}" if len(s) else "—")
        cols[3].metric("📉 Lowest score", f"{s.min():.2f}" if len(s) else "—")
    else:
        cols[1].metric("Columns", len(data.columns)); cols[2].metric("Missing cells", int(data.isna().sum().sum())); cols[3].metric("Numeric fields", len(numeric_cols))
def _alt_show(chart):
    chart = chart.configure_axis(labelFontSize=12, titleFontSize=13, titleColor="#303858", labelColor="#4a5470").configure_view(strokeWidth=0)
    try:
        st.altair_chart(chart, use_container_width=True)
    except TypeError:                      # newer Streamlit versions
        st.altair_chart(chart, width="stretch")
def _alt_title(text):
    return alt.TitleParams(text, fontSize=15, fontWeight="bold", color="#303858", anchor="start")
def _label(name):
    return str(name).replace("_", " ")

def chart_hist(data, col, title, color="#7765bd"):
    values = pd.to_numeric(data[col], errors="coerce").dropna()
    if values.empty:
        st.info("There are no records to display in this chart."); return
    counts, edges = np.histogram(values, bins=22)          # only 22 bars are sent to the browser
    hist = pd.DataFrame({"start": edges[:-1], "end": edges[1:], "Records": counts})
    hist["Range"] = hist["start"].round(1).astype(str) + " to " + hist["end"].round(1).astype(str)
    chart = alt.Chart(hist).mark_bar(color=color, opacity=.92).encode(
        x=alt.X("start:Q", bin="binned", title=_label(col)), x2=alt.X2("end"),
        y=alt.Y("Records:Q", title="Number of records"), tooltip=["Range", "Records"]
    ).properties(title=_alt_title(title), height=420)
    _alt_show(chart)

def chart_bar(data, x, y, title, horizontal=False):
    d = data[[x, y]].copy(); d[x] = d[x].astype(str); d[y] = pd.to_numeric(d[y], errors="coerce")
    color = alt.Color(f"{x}:N", legend=None, scale=alt.Scale(scheme="tealblues"))
    tip = [alt.Tooltip(f"{x}:N", title=_label(x)), alt.Tooltip(f"{y}:Q", title=_label(y), format=".2f")]
    if horizontal:
        enc = dict(y=alt.Y(f"{x}:N", sort=None, title=_label(x)), x=alt.X(f"{y}:Q", title=_label(y)))
    else:
        enc = dict(x=alt.X(f"{x}:N", sort=None, title=_label(x), axis=alt.Axis(labelAngle=-22)), y=alt.Y(f"{y}:Q", title=_label(y)))
    chart = alt.Chart(d).mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5).encode(color=color, tooltip=tip, **enc).properties(title=_alt_title(title), height=420)
    _alt_show(chart)

SCATTER_MAX_POINTS = 2500
def chart_scatter(data, x, y, title):
    points = data[[x, y]].dropna()
    sampled = len(points) > SCATTER_MAX_POINTS
    if sampled: points = points.sample(SCATTER_MAX_POINTS, random_state=7)   # same picture, much faster page
    chart = alt.Chart(points).mark_circle(size=38, opacity=.45, color="#557eae").encode(
        x=alt.X(f"{x}:Q", scale=alt.Scale(zero=False), title=_label(x)),
        y=alt.Y(f"{y}:Q", scale=alt.Scale(zero=False), title=_label(y)),
        tooltip=[alt.Tooltip(f"{x}:Q", title=_label(x)), alt.Tooltip(f"{y}:Q", title=_label(y))]
    ).properties(title=_alt_title(title), height=420)
    _alt_show(chart)
    if sampled: st.caption(f"Chart shows a random sample of {SCATTER_MAX_POINTS:,} records to keep the page fast.")

@st.cache_data(show_spinner=False, max_entries=32)
def _pie_png(data, names, values, title):
    vals = pd.to_numeric(data[values], errors="coerce").fillna(0)
    labels = data[names].astype(str)
    valid = vals > 0
    if not valid.any(): return None
    vals, labels = vals[valid], labels[valid]
    fallback = ["#244b9b","#438fe5","#12b886","#ffb020","#8b6ce8","#f06b8d","#20b8c5"]
    named = {"low":"#244b9b","medium":"#438fe5","high":"#e5484d"}      # risk levels keep meaningful colours
    colors = [named.get(l.lower(), fallback[i % len(fallback)]) for i, l in enumerate(labels)]
    total = float(vals.sum())
    fig, ax = plt.subplots(figsize=(7.6,4.6))
    wedges, texts, autotexts = ax.pie(
        vals, labels=None, autopct=lambda p: f"{p:.1f}%" if p >= 4 else "",   # tiny slices are shown in the legend only
        startangle=90, counterclock=False, colors=colors,
        pctdistance=.78, wedgeprops={"width":.43,"edgecolor":"white","linewidth":2}
    )
    for t in autotexts:
        t.set_color("white"); t.set_fontweight("bold"); t.set_fontsize(10)
    for w, l, v, c in zip(wedges, labels, vals, colors):                      # thin slices get an arrow so they are not missed
        if v / total * 100 < 4:
            ang = np.deg2rad((w.theta1 + w.theta2) / 2); x, y = np.cos(ang), np.sin(ang)
            ax.annotate(f"{l}: {v:,.0f} ({v/total*100:.1f}%)", xy=(.97*x, .97*y), xytext=(x - (.18 if x < 0 else -.18), 1.2),
                        ha="right" if x < 0 else "left", va="center", fontsize=10, fontweight="bold", color=c,
                        arrowprops=dict(arrowstyle="-", color=c, linewidth=1.6, shrinkA=0, shrinkB=0))
    ax.legend(wedges, [f"{l}: {v:,.0f} ({v/total*100:.1f}%)" for l, v in zip(labels, vals)],
              loc="center left", bbox_to_anchor=(1.0, .5), frameon=False, fontsize=10)
    ax.set_title(title, weight="bold", color="#263653", pad=34)
    ax.axis("equal")
    return _fig_to_png(fig)
def chart_pie(data, names, values, title):
    png = _pie_png(data[[names, values]].copy(), names, values, title)
    if png is None: st.info("There are no records to display in this chart.")
    else: _show_png(png)
STUDIO_PALETTES = ["Purples","Blues","crest","viridis","mako","rocket","Set2","tab10","coolwarm"]
def _group_x(d, xcol, max_groups=12):
    """Make X readable and fast: many numeric values -> ranges, many categories -> top groups."""
    d = d.copy(); note = ""
    s = d[xcol]
    if pd.api.types.is_numeric_dtype(s):
        if s.nunique() > max_groups:
            b = pd.qcut(s, q=max_groups, duplicates="drop")
            b = b.cat.rename_categories(lambda i: f"{i.left:g} to {i.right:g}")
            d[xcol] = pd.Categorical(b, categories=list(b.cat.categories), ordered=True)
            note = f"{_label(xcol)} has many different values, so it was grouped into {len(b.cat.categories)} ranges."
        else:
            d[xcol] = pd.Categorical(s, categories=sorted(s.dropna().unique()), ordered=True)
    else:
        top = s.astype(str).value_counts().head(15).index.tolist()
        if s.astype(str).nunique() > 15:
            note = f"Only the 15 most common {_label(xcol)} groups are shown."
        d = d[s.astype(str).isin(top)]
        d[xcol] = pd.Categorical(d[xcol].astype(str), categories=top, ordered=False)
    return d, note

@st.cache_data(show_spinner=False, max_entries=24)
def _studio_png(d, kind, xcol, ycol, palette, title):
    """Draws one Graph Studio chart. Cached, so the same choices are instant the second time."""
    note = ""
    fig, ax = plt.subplots(figsize=(10,5))
    try:
        pal8 = sns.color_palette(palette, 8); main = pal8[5]
        if kind == "Histogram":
            sns.histplot(data=d, x=ycol, bins=20, kde=True, ax=ax, color=main)
        elif kind == "Scatter plot":
            if not pd.api.types.is_numeric_dtype(d[xcol]): raise ChartInputError("Scatter plot needs a numeric X field. Choose a numeric column.")
            if xcol == ycol: raise ChartInputError("Choose two different fields for a scatter plot.")
            pts = d[[xcol, ycol]].dropna()
            if len(pts) > 3000: pts = pts.sample(3000, random_state=7); note = "Showing a random sample of 3,000 records to keep the chart fast."
            sc = ax.scatter(pts[xcol], pts[ycol], c=pts[ycol], cmap=sns.color_palette(palette, as_cmap=True), alpha=.65, s=22)
            fig.colorbar(sc, ax=ax, label=_label(ycol)); ax.set_xlabel(_label(xcol)); ax.set_ylabel(_label(ycol))
        elif kind == "Line chart":
            if xcol == ycol: raise ChartInputError("Choose two different fields for a line chart.")
            g = d.groupby(xcol, observed=True)[ycol].mean().reset_index() if not pd.api.types.is_numeric_dtype(d[xcol]) else d.groupby(xcol)[ycol].mean().reset_index()
            if len(g) > 300: g = g.iloc[::max(1, len(g)//300)]
            sns.lineplot(data=g, x=xcol, y=ycol, marker="o", color=main, ax=ax)
        else:
            if kind != "Pie chart" and kind != "Count chart" and not pd.api.types.is_numeric_dtype(d[ycol]):
                raise ChartInputError("Y must be a numeric field for this chart.")
            if xcol == ycol and kind in ("Bar chart (average by category)", "Line chart"):
                raise ChartInputError("Choose two different fields for X and Y.")
            if kind in ("Box plot", "Violin plot") and xcol == ycol:
                (sns.boxplot if kind == "Box plot" else sns.violinplot)(data=d, y=ycol, color=main, ax=ax)
            else:
                g, note = _group_x(d, xcol)
                n = max(1, g[xcol].nunique())
                if kind == "Bar chart (average by category)":
                    a = g.groupby(xcol, observed=True)[ycol].mean().reset_index()
                    sns.barplot(data=a, x=xcol, y=ycol, hue=xcol, legend=False, palette=palette, ax=ax)
                elif kind == "Count chart":
                    a = g[xcol].value_counts(sort=False).rename_axis(xcol).reset_index(name="Records")
                    sns.barplot(data=a, x=xcol, y="Records", hue=xcol, legend=False, palette=palette, ax=ax)
                elif kind == "Box plot":
                    sns.boxplot(data=g, x=xcol, y=ycol, hue=xcol, legend=False, palette=palette, ax=ax)
                elif kind == "Violin plot":
                    sns.violinplot(data=g, x=xcol, y=ycol, hue=xcol, legend=False, palette=palette, cut=0, inner="quartile", ax=ax)
                elif kind == "Pie chart":
                    counts = g[xcol].value_counts().head(12); counts = counts[counts > 0]
                    ax.pie(counts.values, colors=sns.color_palette(palette, len(counts)), startangle=90, counterclock=False,
                           autopct=lambda p: f"{p:.1f}%" if p >= 4 else "", pctdistance=.78,
                           wedgeprops={"width":.45,"edgecolor":"white","linewidth":2}, textprops={"color":"white","fontweight":"bold"})
                    ax.legend([f"{i}: {v:,}" for i, v in counts.items()], loc="center left", bbox_to_anchor=(1, .5), frameon=False)
                    ax.axis("equal")
                ax.tick_params(axis="x", rotation=25)
                for lbl in ax.get_xticklabels(): lbl.set_ha("right")
        ax.set_title(title, fontsize=15, weight="bold", color="#303858")
        return _fig_to_png(fig), note
    except Exception:
        plt.close(fig); raise
def show_summary_table(data, col):
    s=data[col].dropna()
    if s.empty: st.info("No values available for this selection."); return
    mode=s.mode(); vals={"Count":s.count(),"Sum":s.sum(),"Mean":s.mean(),"Median":s.median(),"Mode":mode.iloc[0] if len(mode) else np.nan,"Standard deviation":s.std(),"Variance":s.var(),"Minimum":s.min(),"Maximum":s.max(),"Range":s.max()-s.min()}
    st.dataframe(pd.DataFrame({"Calculation":list(vals.keys()),"Result":[round(float(v),3) if pd.notna(v) else None for v in vals.values()]}),hide_index=True,use_container_width=True)

# -------------------- LOGIN --------------------
if "auth_user" not in st.session_state:
    st.session_state.auth_user = None

if st.session_state.auth_user is None:
    st.markdown("""
    <div style="max-width:1120px;margin:1.8rem auto .5rem;display:flex;align-items:center;gap:10px;padding:0 8px">
      <div style="width:42px;height:42px;border-radius:13px;background:#204795;color:white;display:flex;align-items:center;justify-content:center;font-size:22px">🎓</div>
      <div style="font-family:Manrope,sans-serif;font-size:20px;font-weight:800;color:#1d3d82">Student Performance Analysis</div>
    </div>
    """, unsafe_allow_html=True)
    left, right = st.columns([1.08, 0.92], gap="large")
    with left:
        st.markdown("""
        <div class="auth-photo">
          <div style="display:inline-block;background:#ffffff24;border:1px solid #ffffff55;border-radius:30px;padding:7px 12px;font-size:10px;letter-spacing:1.6px;font-weight:800;margin-bottom:20px;width:max-content">STUDENT PERFORMANCE ANALYSIS</div>
          <h2>Student Performance<br>Analysis Dashboard</h2>
          <p>View individual academic records, examine exam scores, attendance and study habits, and understand academic risk indicators.</p>
          <div style="font-size:11px;letter-spacing:1px;color:#e3edff;margin-top:22px">EXAM SCORES • ATTENDANCE • STUDY HABITS</div>
        </div>
        """, unsafe_allow_html=True)
    with right:
        st.markdown("""
        <div class="auth-panel">
          <div style="color:#3478d0;font-size:11px;font-weight:800;letter-spacing:2px;margin-bottom:10px">STUDENT PERFORMANCE ANALYSIS</div>
          <h1 style="margin:0 0 7px">Welcome Back 👋</h1>
          <p style="color:#71809b;font-size:14px;margin:0 0 24px">Sign in to explore student records, performance insights and academic risk indicators.</p>
        """, unsafe_allow_html=True)
        if user_count("admin") == 0:
            st.markdown("<div style='font-weight:700;color:#294b89;margin:0 0 10px'>First-time administrator setup</div>", unsafe_allow_html=True)
            with st.form("admin_setup"):
                au = st.text_input("Admin username", placeholder="Enter admin username")
                ap = st.text_input("Password (at least 8 characters)", type="password", placeholder="Create a password")
                ap2 = st.text_input("Confirm password", type="password", placeholder="Re-enter password")
                ok = st.form_submit_button("Create administrator account", use_container_width=True, type="primary")
            if ok:
                if not au.strip() or len(ap) < 8:
                    st.error("Enter a username and a password with at least 8 characters.")
                elif ap != ap2:
                    st.error("Passwords do not match.")
                else:
                    create_user(au, ap, "admin")
                    st.success("Administrator account created. You can now log in.")
                    st.rerun()
        else:
            with st.form("login_form"):
                un = st.text_input("Username", placeholder="Enter your username")
                pw = st.text_input("Password", type="password", placeholder="Enter your password")
                remember = st.checkbox("Remember me", value=True)
                go = st.form_submit_button("Sign in", use_container_width=True, type="primary")
            if go:
                acc = authenticate(un, pw)
                if acc:
                    st.session_state.auth_user = acc
                    st.rerun()
                else:
                    st.error("Incorrect username or password. Please try again.")
            st.markdown("<div style='font-size:12px;color:#71809b;margin-top:13px'>Student accounts are created by the administrator and linked to one assigned dataset record.</div>", unsafe_allow_html=True)
        st.markdown("<div style='border-top:1px solid #e7edf5;margin-top:20px;padding-top:14px;color:#8994a8;font-size:11px;text-align:center'>Secure classroom portal · Personal academic record access</div></div>", unsafe_allow_html=True)
    st.stop()

current_user=st.session_state.auth_user
full_df = df.copy()   # all students; used only for class averages
if "Record_Number" in df.columns and current_user["role"]=="student":
    df=df.loc[df["Record_Number"]==int(current_user["record_number"])].copy()
    if df.empty: st.error("Assigned dataset record is unavailable. Contact the administrator."); st.stop()
    numeric_cols=[c for c in df.select_dtypes(include=np.number).columns if c!="Record_Number"]
    category_cols=df.select_dtypes(include=["object","category","bool"]).columns.tolist()
    score_col="Exam_Score" if "Exam_Score" in df.columns else score_col

# -------------------- DIRECT DASHBOARD ENTRY --------------------
# After login, users land directly on the dashboard. No extra welcome/entry page.

# -------------------- NAV + GLOBAL FILTERS --------------------
st.sidebar.markdown("# 🎓 STUDENT ANALYSIS")
st.sidebar.caption("STUDENT PERFORMANCE ANALYSIS")
st.sidebar.markdown("---")
menu = ["🏠  Overview","🚦  Academic Risk Assessment","📊  Academic Performance","📅  Attendance Insights","📚  Study Habits","🧩  Student Factors","🧮  Calculation Lab","📈  Graph Studio","🗂️  Student Record Explorer","💡  Reports & Guide"]
page=st.sidebar.radio("WORKSPACE",menu,label_visibility="visible")
st.sidebar.markdown("---")
st.sidebar.markdown(f"**Signed in:** {current_user['username']}")
st.sidebar.caption("Administrator" if current_user["role"]=="admin" else "Student · Personal record view")
if current_user["role"] == "admin":
    with st.sidebar.expander("＋ Create student account"):
        st.caption("Assign one dataset record to each student account.")
        with st.form("admin_create_student"):
            new_student_user = st.text_input("Student username", key="new_student_username")
            new_student_pass = st.text_input("Temporary password (8+ characters)", type="password", key="new_student_password")
            assigned_record = st.number_input("Dataset record number", min_value=1, max_value=len(df), value=1, step=1, key="assigned_student_record")
            create_student = st.form_submit_button("Create student account", use_container_width=True)
        if create_student:
            if not new_student_user.strip() or len(new_student_pass) < 8:
                st.error("Enter a username and a password with at least 8 characters.")
            elif record_is_assigned(int(assigned_record)):
                st.error("This record is already assigned to another student account.")
            else:
                try:
                    create_user(new_student_user, new_student_pass, "student", int(assigned_record))
                    st.success(f"Student account created and linked to record #{int(assigned_record)}.")
                except sqlite3.IntegrityError:
                    st.error("This username already exists. Choose another one.")
    with st.sidebar.expander("🗑️ Delete student account"):
        students_list = list_student_accounts()
        if not students_list:
            st.caption("No student accounts found.")
        else:
            stu_options = [f"{u} (Record #{r})" for u, r in students_list]
            with st.form("admin_delete_student"):
                chosen_stu_label = st.selectbox("Select student account", stu_options, key="delete_student_select")
                confirm_del = st.checkbox("Confirm permanent deletion", value=False, key="confirm_delete_student")
                del_btn = st.form_submit_button("Delete student account", use_container_width=True)
            if del_btn:
                if not confirm_del:
                    st.warning("Please check the confirmation box first.")
                else:
                    target_username = chosen_stu_label.split(" (Record #")[0].strip().lower()
                    if delete_student_account(target_username):
                        st.success(f"Student account '{target_username}' deleted.")
                        st.rerun()
                    else:
                        st.error("Could not delete this student account.")
with st.sidebar.expander("✏️ Change username"):
    with st.form("change_username_form"):
        new_uname = st.text_input("New username", value="", placeholder="Enter new username", key="new_username_input")
        uname_pw = st.text_input("Confirm password", type="password", key="username_confirm_pw")
        submit_uname = st.form_submit_button("Update username", use_container_width=True)
    if submit_uname:
        if not new_uname.strip():
            st.error("Please enter a new username.")
        elif not authenticate(current_user["username"], uname_pw):
            st.error("Password is incorrect.")
        else:
            ok_u, res_u = update_username(current_user["username"], new_uname)
            if ok_u:
                st.session_state.auth_user["username"] = res_u
                st.success(f"Username updated to '{res_u}'.")
                st.rerun()
            else:
                st.error(res_u)
with st.sidebar.expander("🔐 Change password"):
    with st.form("change_password_form"):
        old=st.text_input("Current password",type="password",key="old_password"); new=st.text_input("New password",type="password",key="new_password")
        submit_pw = st.form_submit_button("Update password", use_container_width=True)
    if submit_pw:
        if authenticate(current_user["username"],old) and len(new)>=8: update_password(current_user["username"],new); st.success("Password updated.")
        elif len(new)<8: st.error("New password must have at least 8 characters.")
        else: st.error("Current password is incorrect.")
st.sidebar.markdown("---")
filtered=df.copy()
if current_user["role"]=="admin":
    st.sidebar.markdown("### 🎛️ Quick filters")
    for col in [c for c in ["Gender","School_Type","Attendance_Category","Study_Hours_Category","Motivation_Level"] if c in df.columns]:
        opts=sorted(df[col].dropna().astype(str).unique().tolist()); chosen=st.sidebar.multiselect(col.replace("_"," "),opts,default=opts,key="global_"+col); filtered=filtered[filtered[col].astype(str).isin(chosen)]
st.sidebar.caption(f"Showing {len(filtered):,} of {len(df):,} records")
st.sidebar.markdown("---")
if st.sidebar.button("↪ Logout", use_container_width=True):
    st.session_state.auth_user = None
    st.rerun()

# -------------------- OVERVIEW --------------------
if page==menu[0]:
    if current_user["role"] == "student":
        student = df.iloc[0]
        risk = risk_assessment(df).iloc[0]
        st.markdown(f"""<div style="padding:30px 32px;border-radius:22px;background:linear-gradient(110deg,#1d3d91 0%,#3478d0 58%,#63a8ff 100%);color:white;box-shadow:0 12px 30px #26345a20;margin-bottom:22px">
        <div style="font-size:11px;letter-spacing:2px;font-weight:800;color:#dceaff">PERSONAL STUDENT DASHBOARD</div>
        <h1 style="font-family:Manrope,sans-serif;color:white;font-size:32px;margin:9px 0 5px">Welcome back, {current_user['username'].title()}!</h1>
        <p style="color:#e7f1ff;margin:0">Here is your academic progress and current study standing.</p>
        </div>""", unsafe_allow_html=True)
        a,b,c,d=st.columns(4)
        if score_col and pd.notna(pd.to_numeric(student.get(score_col),errors="coerce")): a.metric("Your exam score",f"{float(student[score_col]):g}")
        if "Attendance" in student.index: b.metric("Attendance",f"{float(student['Attendance']):g}%" if pd.notna(student['Attendance']) else "—")
        if "Hours_Studied" in student.index: c.metric("Study hours",f"{float(student['Hours_Studied']):g}" if pd.notna(student['Hours_Studied']) else "—")
        d.metric("Academic standing",str(risk["Academic_Risk"]))
        section("Your academic condition","This status is calculated from the recorded marks, attendance, study hours, and tutoring data.")
        if risk["Academic_Risk"] == "High": st.error("Your record shows several areas that need attention. Review the suggestions below and discuss them with your teacher.")
        elif risk["Academic_Risk"] == "Medium": st.warning("Your academic progress is developing, but a few areas need improvement.")
        else: st.success("Your current record has a low number of warning indicators. Keep up your consistent effort.")
        suggestions=[]
        if "Attendance" in student.index and pd.notna(pd.to_numeric(student["Attendance"],errors="coerce")) and float(student["Attendance"])<85:
            suggestions.append("Improve attendance by attending classes regularly.")
        if "Hours_Studied" in student.index and pd.notna(pd.to_numeric(student["Hours_Studied"],errors="coerce")) and float(student["Hours_Studied"])<20:
            suggestions.append("Build a steady study timetable and include daily revision.")
        if score_col and pd.notna(pd.to_numeric(student.get(score_col),errors="coerce")) and float(student[score_col])<60:
            suggestions.append("Focus on weak topics, practise questions, and ask your teacher when a concept is unclear.")
        if not suggestions: suggestions.append("Maintain your current routine and keep reviewing your progress.")
        for item in suggestions: st.write("• "+item)
        with st.expander("View my academic record"):
            st.dataframe(student.drop(labels=["Record_Number"],errors="ignore").rename("Your details").to_frame(),use_container_width=True)
        st.caption("Your account can only access the dataset record assigned by the administrator. Academic standing is a transparent rule-based indicator, not an AI/ML prediction.")
    else:
        hero("Student Performance Analytics","Your academic data, transformed into clear and interactive insights.","✦ DIGITAL OVERVIEW")
        metric_strip(filtered)
        section("📌 Performance at a glance","Start here for a quick view of score patterns and student learning indicators.")
        left,right=st.columns(2)
        with left:
            if score_col: chart_hist(filtered,score_col,"Exam score distribution","#3478d0")
        with right:
            if score_col and "School_Type" in filtered.columns:
                g=filtered.groupby("School_Type",as_index=False)[score_col].mean(); chart_bar(g,"School_Type",score_col,"Average score by school type")
        left,right=st.columns(2)
        with left:
            if score_col and "Hours_Studied" in filtered.columns: chart_scatter(filtered,"Hours_Studied",score_col,"Study hours vs exam score")
        with right:
            if score_col and "Attendance" in filtered.columns: chart_scatter(filtered,"Attendance",score_col,"Attendance vs exam score")
        section("🧾 Dataset preview","A quick sample of the records currently included by your sidebar filters.")
        st.dataframe(filtered.head(12),hide_index=True,use_container_width=True)

# -------------------- ACADEMIC RISK ASSESSMENT --------------------
elif page==menu[1]:
    hero("Academic Risk Assessment","Check a student's academic condition using their record number.","🚦 STUDENT SUPPORT INDICATORS")
    st.markdown('<div class="small-note">This is a transparent, rule-based academic risk indicator — not an AI/ML prediction or a guaranteed future result.</div>',unsafe_allow_html=True)

    # Risk summary remains available to administrators.
    risk_all=risk_assessment_cached(df)
    risk_df=risk_all.loc[filtered.index]
    if current_user["role"]=="admin":
        lo=int((risk_df.Academic_Risk=="Low").sum()); me=int((risk_df.Academic_Risk=="Medium").sum()); hi=int((risk_df.Academic_Risk=="High").sum())
        a,b,c,d=st.columns(4)
        a.metric("Records assessed",f"{len(risk_df):,}")
        b.metric("Low risk",f"{lo:,}")
        c.metric("Medium risk",f"{me:,}")
        d.metric("High risk",f"{hi:,}")
        counts=risk_df.Academic_Risk.value_counts().reindex(["Low","Medium","High"],fill_value=0).rename_axis("Risk level").reset_index(name="Records")
        chart_pie(counts,"Risk level","Records","Academic risk distribution")
        rv=risk_df.sort_values(["Risk_Points",score_col],ascending=[False,True]) if score_col else risk_df.sort_values("Risk_Points",ascending=False)
        cols=[c for c in ["Record_Number","Academic_Risk","Risk_Points","Exam_Score","Previous_Scores","Attendance","Hours_Studied","Tutoring_Sessions","Risk_Indicators"] if c in rv]
        with st.expander("View overall risk assessment records"):
            st.dataframe(rv[cols],use_container_width=True,hide_index=True)
            st.download_button("Download risk assessment CSV",rv[cols].to_csv(index=False).encode(),"student_academic_risk_assessment.csv","text/csv")

    # Individual student lookup is available only on this page.
    @_fragment
    def risk_lookup():
        section("Find a student's academic condition","Enter the Student Record ID to view the risk level and academic details.")
        if "Record_Number" in df.columns and not df.empty:
            if current_user["role"]=="admin":
                lookup_id = st.number_input(
                    "Enter Student Record ID",
                    min_value=int(df["Record_Number"].min()),
                    max_value=int(df["Record_Number"].max()),
                    value=int(df["Record_Number"].min()),
                    step=1,
                    key="risk_student_record_lookup"
                )
            else:
                assigned_id = int(df.iloc[0]["Record_Number"])
                lookup_id = st.number_input(
                    "Enter your Student Record ID",
                    min_value=1,
                    max_value=max(1, int(df["Record_Number"].max())),
                    value=assigned_id,
                    step=1,
                    key="risk_student_record_lookup"
                )

            lookup_data = df.loc[df["Record_Number"] == int(lookup_id)].copy()
            if lookup_data.empty:
                st.warning("This Student Record ID is not assigned to your account. Please enter your own ID or contact the administrator.")
            else:
                individual_risk = risk_all.loc[lookup_data.index].iloc[0]
                risk_level = individual_risk["Academic_Risk"]
                risk_points = int(individual_risk["Risk_Points"])
                if risk_level == "High":
                    st.error(f"Academic Condition: {risk_level} Risk · {risk_points} points")
                elif risk_level == "Medium":
                    st.warning(f"Academic Condition: {risk_level} Risk · {risk_points} points")
                else:
                    st.success(f"Academic Condition: {risk_level} Risk · {risk_points} points")

                st.write("**Current academic indicators**")
                st.info(individual_risk["Risk_Indicators"])
                detail_cols=[c for c in ["Exam_Score","Previous_Scores","Attendance","Hours_Studied","Tutoring_Sessions"] if c in individual_risk.index]
                if detail_cols:
                    details=individual_risk[detail_cols].rename("Student value").to_frame()
                    details.index=[str(c).replace("_"," ") for c in details.index]
                    st.dataframe(details,use_container_width=True)

                st.caption("Use this result as a supportive guide. Discuss concerns with a teacher or academic advisor.")
        else:
            st.warning("Student Record ID is not available in the dataset.")
    risk_lookup()

# -------------------- ACADEMIC PERFORMANCE --------------------
elif page==menu[2]:
    hero("Academic Performance","Explore score distribution, score spread, and relationships with previous results.","▥ ACADEMIC INSIGHTS")
    if score_col:
        # slider range comes from the full dataset; the data shown below also respects the sidebar filters
        lo=int(df[score_col].min()); hi=int(df[score_col].max())
        score_range=st.slider("🎚️ Focus on an exam-score range",lo,hi,(lo,hi)) if lo<hi else (lo,hi)   # a student account has one record, so there is no range to choose
        data=filtered[filtered[score_col].between(*score_range)]
        metric_strip(data)
        a,b=st.columns(2)
        with a: chart_hist(data,score_col,"Exam score distribution")
        with b:
            @st.cache_data(show_spinner=False, max_entries=16)
            def _boxen_png(series):
                fig,ax=plt.subplots(figsize=(8,4.2)); sns.boxenplot(y=series,color="#b9a8e6",ax=ax); ax.set_title("Exam score spread",weight="bold"); return _fig_to_png(fig)
            _show_png(_boxen_png(data[score_col]))
        if "Previous_Scores" in data.columns: chart_scatter(data,"Previous_Scores",score_col,"Previous score vs current exam score")
        section("Detailed score statistics")
        show_summary_table(data,score_col)
    else: st.warning("No exam-score field detected in the main CSV.")

# -------------------- ATTENDANCE --------------------
elif page==menu[3]:
    hero("Attendance Insights","Understand attendance levels and how they vary with academic scores.","◷ ATTENDANCE TRACKER")
    if "Attendance" in filtered.columns:
        a,b,c=st.columns(3); a.metric("Average attendance",f"{filtered.Attendance.mean():.1f}%"); b.metric("Highest",f"{filtered.Attendance.max():.0f}%"); c.metric("Lowest",f"{filtered.Attendance.min():.0f}%")
        x,y=st.columns(2)
        with x: chart_hist(filtered,"Attendance","Attendance distribution","#35a58d")
        with y:
            if "Attendance_Category" in filtered.columns and score_col:
                z=filtered.groupby("Attendance_Category",as_index=False)[score_col].mean(); chart_bar(z,"Attendance_Category",score_col,"Average score by attendance category")
        if score_col: chart_scatter(filtered,"Attendance",score_col,"Attendance vs exam score")
        if attendance_summary is not None:
            with st.expander("📄 View original notebook attendance summary"): st.dataframe(attendance_summary,use_container_width=True,hide_index=True)
    else: st.warning("Attendance column not found in the main CSV.")

# -------------------- STUDY HABITS --------------------
elif page==menu[4]:
    hero("Study Habits","Explore study time, score categories, and the relationship between study hours and marks.","◴ LEARNING PATTERNS")
    if "Hours_Studied" in filtered.columns:
        a,b,c=st.columns(3); a.metric("Average study hours",f"{filtered.Hours_Studied.mean():.1f}"); b.metric("Maximum hours",f"{filtered.Hours_Studied.max():.0f}"); c.metric("Average exam score",f"{filtered[score_col].mean():.2f}" if score_col else "—")
        x,y=st.columns(2)
        with x: chart_hist(filtered,"Hours_Studied","Study-hours distribution","#e6a23c")
        with y:
            if "Study_Hours_Category" in filtered.columns and score_col:
                z=filtered.groupby("Study_Hours_Category",as_index=False)[score_col].mean(); chart_bar(z,"Study_Hours_Category",score_col,"Average score by study category")
        if score_col:
            @st.cache_data(show_spinner=False, max_entries=16)
            def _reg_png(sub_df, y_name):
                fig,ax=plt.subplots(figsize=(9,4.4)); sns.regplot(data=sub_df,x="Hours_Studied",y=y_name,scatter_kws={"alpha":.28},line_kws={"color":"#8a5bb5"},ax=ax); ax.set_title("Study hours and exam-score trend",weight="bold"); return _fig_to_png(fig)
            _show_png(_reg_png(filtered[["Hours_Studied", score_col]], score_col))
        if study_summary is not None:
            with st.expander("📄 View original notebook study-hours summary"): st.dataframe(study_summary,use_container_width=True,hide_index=True)
    else: st.warning("Hours_Studied column not found.")

# -------------------- FACTORS --------------------
elif page==menu[5]:
    hero("Student Factors","Compare academic results across learning and background factors.","◈ FACTOR EXPLORER")
    if category_cols and score_col:
        factor=st.selectbox("Choose a factor to compare",category_cols)
        grouped=filtered.groupby(factor,dropna=False).agg(Records=(score_col,"size"),Average_score=(score_col,"mean"),Median_score=(score_col,"median")).reset_index().sort_values("Average_score",ascending=False)
        x,y=st.columns([1.15,1])
        with x: chart_bar(grouped,factor,"Average_score",f"Average exam score by {factor.replace('_',' ')}")
        with y: st.dataframe(grouped,use_container_width=True,hide_index=True)
        st.caption("These are descriptive group comparisons, not proof that a factor causes a score change.")
        st.divider()
        section("Category distribution", "Use this chart to view how records are distributed across the selected factor.")
        distribution=filtered[factor].fillna("Not recorded").astype(str).value_counts().rename_axis(factor).reset_index(name="Records")
        chart_pie(distribution,factor,"Records",f"Record distribution by {factor.replace('_',' ')}")
    else: st.warning("Categorical fields or exam score are unavailable.")

# -------------------- CALCULATION LAB --------------------
elif page==menu[6]:
    hero("Calculation Lab","Explore descriptive statistics and calculate new values from your dataset.","∑ DATA WORKBENCH")
    st.markdown('<div class="small-note">Choose one numeric column to explore its statistics. Use the second section when you want to calculate a new value from two columns.</div>',unsafe_allow_html=True)
    if numeric_cols:
        col=st.selectbox("Select a numeric column",numeric_cols)
        s=pd.to_numeric(filtered[col],errors="coerce").dropna()
        if len(s):
            mode=s.mode()
            stats={
                "Number of values":s.count(), "Total / Sum":s.sum(), "Mean / Average":s.mean(),
                "Median":s.median(), "Mode":mode.iloc[0] if not mode.empty else np.nan,
                "Minimum":s.min(), "Maximum":s.max(), "Range":s.max()-s.min(),
                "First quartile (Q1)":s.quantile(.25), "Third quartile (Q3)":s.quantile(.75),
                "Interquartile range (IQR)":s.quantile(.75)-s.quantile(.25),
                "Standard deviation":s.std(), "Variance":s.var(),
                "Coefficient of variation (%)":(s.std()/s.mean()*100) if s.mean()!=0 else np.nan,
                "Skewness":s.skew(), "Kurtosis":s.kurt()
            }
            st.caption(f"Statistics are calculated from {len(s):,} non-missing values after applying the sidebar filters.")
            chosen=st.multiselect("Choose which results to display",list(stats.keys()),default=["Mean / Average","Median","Minimum","Maximum","Standard deviation","Interquartile range (IQR)"])
            if chosen:
                cards=st.columns(min(4,len(chosen)))
                for i,name in enumerate(chosen):
                    value=stats[name]
                    cards[i%len(cards)].metric(name,f"{value:,.3f}" if pd.notna(value) else "—")
                result_table=pd.DataFrame({"Calculation":chosen,"Result":[stats[k] for k in chosen]})
                with st.expander("View calculation table"):
                    st.dataframe(result_table,hide_index=True,use_container_width=True)
                st.download_button("Download selected statistics",result_table.to_csv(index=False).encode(),"descriptive_statistics.csv","text/csv")
            else:
                st.info("Select at least one calculation to display its result.")
        else:
            st.warning("No numeric values are available for this column after filtering.")

        st.divider()
        section("Custom two-column calculator","Create a new result for every student using two numeric columns.")
        c1,c2=st.columns(2)
        left=c1.selectbox("First column",numeric_cols,key="calc_left")
        right=c2.selectbox("Second column",numeric_cols,index=min(1,len(numeric_cols)-1),key="calc_right")
        operation=st.selectbox("Choose operation",["Add (+)","Subtract (−)","Multiply (×)","Divide (÷)","Percentage change (%)"])
        if st.button("Calculate new column",type="primary"):
            temp=filtered[[left,right]].copy()
            if operation=="Add (+)": temp["Calculated Result"]=temp[left]+temp[right]
            elif operation=="Subtract (−)": temp["Calculated Result"]=temp[left]-temp[right]
            elif operation=="Multiply (×)": temp["Calculated Result"]=temp[left]*temp[right]
            elif operation=="Divide (÷)": temp["Calculated Result"]=temp[left]/temp[right].replace(0,np.nan)
            else: temp["Calculated Result"]=np.where(temp[right]!=0,((temp[left]-temp[right])/temp[right])*100,np.nan)
            valid=pd.to_numeric(temp["Calculated Result"],errors="coerce").dropna()
            st.dataframe(temp.head(100),use_container_width=True,hide_index=True)
            a,b,c=st.columns(3)
            a.metric("Rows calculated",f"{len(temp):,}")
            b.metric("Average result",f"{valid.mean():,.3f}" if len(valid) else "—")
            c.metric("Valid results",f"{len(valid):,}")
            st.download_button("Download calculated dataset",temp.to_csv(index=False).encode(),"custom_calculation.csv","text/csv")

    else:
        st.warning("No numeric columns are available in the dataset.")

# -------------------- GRAPH STUDIO --------------------
elif page==menu[7]:
    hero("Custom Graph Studio","Build your own visualizations. Choose chart type, variables, labels, and chart colors.","✧ VISUALIZATION LAB")
    st.markdown('<div class="small-note">Quick guide: select a chart type → choose the required columns → press Generate. For scatter and line charts, X should be numeric or ordered where possible.</div>',unsafe_allow_html=True)
    graph_types=["Histogram","Bar chart (average by category)","Count chart","Line chart","Scatter plot","Box plot","Violin plot","Pie chart"]

    @_fragment          # only this block reruns when you change a choice or press Generate, so the page stays fast
    def graph_studio():
        x_options=[c for c in df.columns if c!="Record_Number"]
        y_options=numeric_cols if numeric_cols else x_options
        x_default=next((i for i,c in enumerate(x_options) if c not in numeric_cols),0)
        y_default=y_options.index(score_col) if score_col in y_options else 0
        kind=st.selectbox("📊 Visualization type",graph_types,key="gs_kind")
        xcol=st.selectbox("X / Category field",x_options,index=x_default,key="gs_x")
        ycol=st.selectbox("Y / Numeric field",y_options,index=y_default,key="gs_y")
        palette=st.selectbox("🎨 Color palette",STUDIO_PALETTES,key="gs_palette")
        swatches="".join(f'<span style="display:inline-block;width:34px;height:16px;background:{c};"></span>' for c in sns.color_palette(palette,8).as_hex())
        st.markdown(f'<div style="border-radius:8px;overflow:hidden;display:inline-block;margin:-4px 0 12px;box-shadow:0 2px 8px #0002">{swatches}</div>',unsafe_allow_html=True)
        chart_title=st.text_input("Chart title",value=f"{kind}: {ycol} by {xcol}",key=f"gs_title_{kind}_{xcol}_{ycol}")
        if st.button("✨ Generate my graph",type="primary",key="gs_go"):
            try:
                with st.spinner("Drawing your graph..."):
                    cols=list(dict.fromkeys([xcol,ycol]))
                    png,note=_studio_png(filtered[cols].copy(),kind,xcol,ycol,palette,chart_title)
                st.session_state["gs_last"]=(png,f"Graph generated using {len(filtered):,} filtered records."+(f" {note}" if note else ""))
            except ChartInputError as e:
                st.session_state.pop("gs_last",None); st.warning(str(e))
            except Exception as e:
                st.session_state.pop("gs_last",None); st.error(f"Could not create this chart: {e}")
        last=st.session_state.get("gs_last")
        if last:
            _show_png(last[0]); st.success(last[1])
    graph_studio()

# -------------------- STUDENT RECORD EXPLORER --------------------
elif page==menu[8]:
    hero("Student Record Explorer","Check each student's individual marks and see practical ways to improve.","▤ STUDENT RECORDS")

    @_fragment
    def record_explorer():
        # Admins can inspect every record; student accounts are already limited to their assigned record.
        records = df.copy()
        if current_user["role"] == "admin":
            records = df.copy()

        if "Record_Number" in records.columns and not records.empty:
            record_options = records["Record_Number"].astype(int).tolist()
            selected_record = int(st.number_input(
                "Choose student record number",
                min_value=int(min(record_options)), max_value=int(max(record_options)),
                value=int(min(record_options)), step=1, key="student_record_lookup"
            ))
            if selected_record not in set(record_options):
                st.warning("This record number is not available. Please enter another one.")
                return
            student = records.loc[records["Record_Number"] == selected_record].iloc[0]

            full = full_df
            def num(key):
                v = pd.to_numeric(student.get(key), errors="coerce")
                return None if pd.isna(v) else float(v)
            def class_avg(key):
                return float(pd.to_numeric(full[key], errors="coerce").mean()) if key in full.columns else None
            def class_max(key):
                m = float(pd.to_numeric(full[key], errors="coerce").max()) if key in full.columns else 1.0
                return m if m else 1.0

            st.markdown("""
            <style>
            .rec-score{display:flex;align-items:center;justify-content:space-between;gap:20px;border-radius:22px;padding:26px 32px;color:#fff;box-shadow:0 14px 34px rgba(32,71,149,.22);margin:8px 0 18px}
            .rec-label{font-size:12px;letter-spacing:2px;text-transform:uppercase;font-weight:800;opacity:.9}
            .rec-big{font-size:58px;font-weight:800;line-height:1.05;margin:4px 0 8px}
            .rec-big span{font-size:20px;opacity:.75;font-weight:600;margin-left:4px}
            .rec-chip{display:inline-block;background:rgba(255,255,255,.22);border:1px solid rgba(255,255,255,.45);padding:5px 14px;border-radius:999px;font-weight:700;font-size:13px}
            .rec-sub{margin-top:10px;font-size:14px;opacity:.95}
            .rec-ring{width:120px;height:120px;border-radius:50%;display:flex;align-items:center;justify-content:center;flex-shrink:0}
            .rec-ring-in{width:92px;height:92px;border-radius:50%;background:rgba(20,40,90,.55);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:22px}
            .rec-tile{background:#fff;border:1px solid #e3eaf6;border-radius:18px;padding:16px 18px;box-shadow:0 6px 18px rgba(52,120,208,.08);margin-bottom:12px}
            .rec-ico{font-size:22px}
            .rec-k{color:#71809b;font-size:12px;font-weight:700;letter-spacing:.8px;text-transform:uppercase;margin-top:4px}
            .rec-v{color:#1d3d82;font-size:28px;font-weight:800;margin:2px 0 8px}
            .rec-bar{background:#e8eefb;border-radius:999px;height:8px;overflow:hidden}
            .rec-bar div{height:8px;border-radius:999px;background:linear-gradient(90deg,#3478d0,#6ab0ff)}
            .rec-avg{color:#8994a8;font-size:12px;margin-top:7px}
            .rec-tip{border-radius:14px;padding:12px 16px;margin-bottom:10px;font-size:14px;line-height:1.5}
            .rec-tip.warn{background:#fff7e6;border-left:5px solid #f5a623;color:#7a4a00}
            .rec-tip.good{background:#e9f9f1;border-left:5px solid #2fb67c;color:#0b5a3b}
            </style>
            """, unsafe_allow_html=True)

            section(f"Student Record #{selected_record}", "Individual marks and details for this student.")
            score = num(score_col) if score_col else None
            if score is not None:
                if score < 50: g1, g2, label = "#b91c1c", "#f97316", "⚠ Needs focused improvement"
                elif score < 70: g1, g2, label = "#1d3d82", "#4a9af0", "↗ Room to improve"
                else: g1, g2, label = "#0f766e", "#34c58a", "★ Good performance"
                avg_score = class_avg(score_col)
                pct = max(0, min(100, score))
                sub = f"{score-avg_score:+.1f} compared with the class average ({avg_score:.1f})" if avg_score is not None else ""
                st.markdown(f"""
                <div class="rec-score" style="background:linear-gradient(120deg,{g1},{g2})">
                  <div>
                    <div class="rec-label">Exam Score</div>
                    <div class="rec-big">{score:g}<span>/ 100</span></div>
                    <div class="rec-chip">{label}</div>
                    <div class="rec-sub">{sub}</div>
                  </div>
                  <div class="rec-ring" style="background:conic-gradient(#ffffff {pct*3.6}deg, rgba(255,255,255,.28) 0deg)"><div class="rec-ring-in">{pct:.0f}%</div></div>
                </div>
                """, unsafe_allow_html=True)

            tiles = [("Attendance","📅","%",100.0),("Hours_Studied","📚"," hrs",None),("Previous_Scores","📝","",100.0),
                     ("Tutoring_Sessions","👩‍🏫","",None),("Sleep_Hours","😴"," hrs",None),("Physical_Activity","🏃"," hrs",None)]
            present = [t for t in tiles if t[0] in student.index and num(t[0]) is not None and t[0] in full.columns]
            for i in range(0, len(present), 3):
                cols = st.columns(3)
                for col, (key, icon, unit, mx) in zip(cols, present[i:i+3]):
                    val = num(key); width = max(0, min(100, val / (mx or class_max(key)) * 100)); avg_val = class_avg(key)
                    col.markdown(f'<div class="rec-tile"><div class="rec-ico">{icon}</div><div class="rec-k">{key.replace("_"," ")}</div>'
                                 f'<div class="rec-v">{val:g}{unit}</div><div class="rec-bar"><div style="width:{width:.0f}%"></div></div>'
                                 f'<div class="rec-avg">Class average: {avg_val:.1f}{unit}</div></div>', unsafe_allow_html=True)

            compare_keys = [k for k in [score_col,"Previous_Scores","Attendance","Hours_Studied","Tutoring_Sessions","Sleep_Hours","Physical_Activity"]
                            if k and k in student.index and k in full.columns and num(k) is not None]
            if len(compare_keys) >= 3:
                section("Student vs class average", "Each bar shows the value as a percentage of the highest value in the dataset.")
                stu = [min(100, num(k) / class_max(k) * 100) for k in compare_keys]
                cls = [class_avg(k) / class_max(k) * 100 for k in compare_keys]
                fig, ax = plt.subplots(figsize=(8.5, 4.2)); pos = np.arange(len(compare_keys)); h = 0.36
                ax.barh(pos - h/2, cls, h, color="#c9d6ee", label="Class average")
                ax.barh(pos + h/2, stu, h, color="#3478d0", label="This student")
                ax.set_yticks(pos); ax.set_yticklabels([k.replace("_", " ") for k in compare_keys]); ax.invert_yaxis()
                for k, y0, sv, cv in zip(compare_keys, pos, stu, cls):          # real values next to each bar
                    ax.text(cv + 1, y0 - h/2, f"{class_avg(k):.1f}", va="center", fontsize=8, color="#71809a")
                    ax.text(sv + 1, y0 + h/2, f"{num(k):g}", va="center", fontsize=8, color="#1d3d82", fontweight="bold")
                ax.set_axisbelow(True); ax.grid(axis="y", visible=False); ax.grid(axis="x", color="#e6ebf5", linewidth=.8)
                ax.set_xlim(0, 118); ax.set_xlabel("% of highest value in dataset"); ax.legend(loc="lower right", frameon=False)
                ax.spines[["top", "right"]].set_visible(False); draw(fig)

            with st.expander("Complete student details", expanded=False):
                details = student.drop(labels=["Record_Number"], errors="ignore").rename("Student value").astype(str).to_frame()
                details.index = [str(c).replace("_", " ") for c in details.index]
                st.dataframe(details, use_container_width=True)

            section("How can this student improve?", "Suggestions are based on this student's recorded data, not an AI/ML prediction.")
            suggestions = []
            attendance = num("Attendance"); hours = num("Hours_Studied"); previous = num("Previous_Scores")
            if attendance is not None:
                if attendance < 70: suggestions.append(("warn", "Attendance is below 70%. Attend classes regularly and avoid unnecessary absences."))
                elif attendance < 85:
                    att_avg = class_avg("Attendance")
                    if att_avg is not None and attendance >= att_avg:
                        suggestions.append(("good", f"Attendance ({attendance:g}%) is above the class average ({att_avg:.1f}%). Keep it consistent; reaching 85% or more would make it even stronger."))
                    else:
                        suggestions.append(("warn", "Attendance is below the class average. Try to attend classes more consistently."))
            if hours is not None:
                if hours < 10: suggestions.append(("warn", "Recorded study time is below 10 hours. Build a regular study timetable and increase focused practice."))
                elif hours < 20:
                    h_avg = class_avg("Hours_Studied")
                    if h_avg is not None and hours >= h_avg:
                        suggestions.append(("good", f"Study time ({hours:g} hrs) is at or above the class average ({h_avg:.1f} hrs). Keep the routine and add short revision sessions."))
                    else:
                        suggestions.append(("warn", "Study time is below the class average. Build a regular routine and add short revision sessions."))
            if previous is not None and score is not None:
                if score < previous: suggestions.append(("warn", "The current exam score is lower than the previous score. Review mistakes and practise the topics that caused difficulty."))
                elif score > previous: suggestions.append(("good", "The current exam score is higher than the previous score. Continue the study habits that are working."))
            if score is not None and score < 60:
                suggestions.append(("warn", "Review weak topics, solve practice questions, and ask a teacher for help where needed."))
            if not suggestions:
                suggestions.append(("good", "No low-value indicators were found in the available fields. Keep revising regularly and maintain consistent attendance and study habits."))
            for tone, item in suggestions:
                st.markdown(f'<div class="rec-tip {tone}">{item}</div>', unsafe_allow_html=True)

            st.download_button(
                "Download this student's record",
                student.to_frame().T.to_csv(index=False).encode("utf-8"),
                f"student_record_{selected_record}.csv",
                "text/csv",
                use_container_width=True
            )

            st.divider()
            section("All student records", "Each row represents one student. Select a record number above to inspect an individual student.")
            if st.checkbox("Show the full records table", value=False, key="show_all_records"):
                st.dataframe(records, use_container_width=True, hide_index=True)
                st.download_button(
                    "Download all student records",
                    records.to_csv(index=False).encode("utf-8"),
                    "all_student_records.csv",
                    "text/csv",
                    use_container_width=True
                )
        else:
            st.warning("Student record numbers are not available in this dataset.")
    record_explorer()

# -------------------- REPORTS + USER GUIDE --------------------
elif page==menu[9]:
    hero("Reports & User Guide","A simple step-by-step guide to every dashboard section and its controls.","ⓘ HELP CENTER")
    section("Start here","Follow these steps in order if you are opening the dashboard for the first time.")
    guide=[
        ("01 · Login and accounts","The first run asks you to create an administrator account. Students can sign up with the dataset record number assigned to them. Passwords are stored as salted PBKDF2 hashes in a local SQLite database. This is a classroom demo, not a production identity service."),
        ("02 · Sidebar navigation","Use the left-side WORKSPACE menu to open Overview, Academic Risk Assessment, Academic Performance, Attendance Insights, Study Habits, Student Factors, Calculation Lab, Graph Studio, Student Record Explorer, or Reports & Guide."),
        ("03 · Quick filters","Choose values in the sidebar filters such as Gender, School Type, Attendance Category, Study Hours Category, and Motivation Level. These filters affect the analysis pages and the records shown across the dashboard. The sidebar shows how many records remain."),
        ("04 · Overview","Check the total records, average exam score, highest and lowest scores. The charts show the score distribution and comparisons with study hours, attendance, and school type. The preview table displays a small sample."),
        ("05 · Academic Risk Assessment","Review Low, Medium, and High risk indicators based on exam score, previous scores, attendance, study hours, and tutoring sessions. This is a rule-based screening indicator, not an AI/ML prediction."),
        ("06 · Academic Performance","Use the exam-score range slider to focus on a score interval. The metrics, histogram, score spread, previous-score comparison, and descriptive statistics update for that range and the sidebar filters."),
        ("07 · Attendance Insights","Review average, highest, and lowest attendance. Use the charts to inspect attendance distribution and compare attendance categories with average exam scores. A relationship in a chart does not prove that attendance caused a score change."),
        ("08 · Study Habits","Review average and maximum study hours, score comparisons by study-hours category, and the study-hours versus exam-score trend."),
        ("09 · Student Factors","Choose a categorical factor to compare average and median scores, then inspect a colorful category-distribution chart."),
        ("10 · Calculation Lab","Choose a numeric column to calculate mean, median, mode, quartiles, IQR, standard deviation, variance, coefficient of variation, skewness, and kurtosis. Use the two-column calculator for row-wise arithmetic on any two numeric fields."),
        ("11 · Graph Studio","Choose a graph type, X/category field, Y/numeric field, chart title, and color palette. Click Generate my graph. If a chart needs a categorical X field or numeric fields, follow the on-screen warning and select suitable columns."),
        ("12 · Student Record Explorer","Choose a student record number to see that student's marks and complete details. The page gives simple improvement suggestions based on recorded attendance, study hours, and previous/current scores. Administrators can inspect all records; student accounts only see their assigned record."),
        ("13 · Source files and project scope","The dashboard reads the existing CSV analysis outputs from the same folder as the app. It uses Python, Pandas, NumPy, Matplotlib, Seaborn, and Streamlit. It does not add or train a machine-learning model.")
    ]
    for title,desc in guide:
        with st.expander(title):
            st.write(desc)
    section("How to read the charts")
    st.write("- **Histogram:** shows how frequently values fall into score or attendance ranges.")
    st.write("- **Bar chart:** compares a measure, such as average exam score, across categories.")
    st.write("- **Scatter plot:** each dot represents a record and shows how two numeric fields compare for every student.")
    st.write("- **Box plot:** shows the median, spread, and possible outlying values.")
    st.write("- **Pie chart:** shows how a category is divided into proportions.")
    st.caption("Always interpret charts as summaries of the available dataset. They do not establish cause and effect.")
    section("Required CSV files")
    for filename in [MAIN_CSV,"Attendance_Analysis.csv","Study_Hours_Analysis.csv","Statistical_Analysis.csv","Student_Performance_Insights.csv"]:
        st.write(("✅ Available: " if (BASE/filename).exists() else "⚠️ Not found: ")+filename)
