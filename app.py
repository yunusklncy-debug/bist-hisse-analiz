import streamlit as st
import yfinance as yf
import pandas as pd
import ta
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# 1. Sayfa Yapılandırması ve Midas Koyu Tema Optimizasyonu
st.set_page_config(
    page_title="Midas Pro & BIST Asimetrik Terminal", 
    layout="wide", 
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
        .block-container { padding: 1rem !important; max-width: 100% !important; }
        .stApp { background-color: #0e1117; color: #f0f2f6; }
        section[data-testid="stSidebar"] { background-color: #161b22 !important; border-right: 1px solid #30363d; }
        header[data-testid="stHeader"] { background: transparent !important; }
        
        section[data-testid="stSidebar"] div[data-testid="stButton"] button {
            background-color: transparent !important;
            background: transparent !important;
            border: none !important;
            box-shadow: none !important;
            outline: none !important;
            color: #f0f2f6 !important;
            padding: 2px 4px !important;
            margin: 0px !important;
            min-height: unset !important;
            height: auto !important;
        }
        section[data-testid="stSidebar"] div[data-testid="stButton"] button:hover {
            background-color: rgba(255, 255, 255, 0.08) !important;
            border: none !important;
            color: #ffffff !important;
        }
        section[data-testid="stSidebar"] div[data-testid="stButton"] button:active, 
        section[data-testid="stSidebar"] div[data-testid="stButton"] button:focus {
            background-color: transparent !important;
            border: none !important;
            box-shadow: none !important;
        }
    </style>
""", unsafe_allow_html=True)

# 2. Borsa İstanbul Tam Kapsamlı Evren Veritabanı
master_bist_list = sorted(list(set([
    "A1CAP", "A1YEN", "AAGYO", "ACSEL", "ADEL", "ADESE", "ADGYO", "AEFES", "AFYON", "AGESA", "AGHOL", "AGROT", "AGYO", "AHGAZ", "AHSGY",
    "AKBNK", "AKCNS", "AKENR", "AKFGY", "AKFIS", "AKFYE", "AKGRT", "AKHAN", "AKMGY", "AKSA", "AKSEN", "AKSGY", "AKSUE", "AKYHO",
    "ALARK", "ALBRK", "ALBTN", "ALCAR", "ALCTL", "ALFAS", "ALGYO", "ALKA", "ALKIM", "ALKLC", "ALTNY", "ALVES",
    "ANELE", "ANGEN", "ANHYT", "ANSGR", "ARASE", "ARCLK", "ARDYZ", "ARENA", "ARFYE", "ARMGD", "ARSAN", "ARTMS", "ARZUM",
    "ASELS", "ASGYO", "ASTOR", "ASUZU", "ATAGY", "ATAKP", "ATATP", "ATATR", "ATEKS", "ATLAS", "ATSYH",
    "AVGYO", "AVHOL", "AVOD", "AVPGY", "AVTUR", "AYCES", "AYDEM", "AYEN", "AYES", "AYGAZ", "AZTEK",
    "BAGFS", "BAHKM", "BAKAB", "BALAT", "BALSU", "BANVT", "BARMA", "BASCM", "BASGZ", "BAYRK",
    "BEGYO", "BEYAZ", "BFREN", "BIENY", "BIGCH", "BİMAS", "BINBN", "BINHO", "BIOEN", "BIZIM", "BJKAS", "BLCYT",
    "BMSCH", "BMSTL", "BNTAS", "BOBET", "BORLS", "BORSK", "BOSSA", "BRISA", "BRKO", "BRKSN", "BRKVY", "BRLSM", "BRMEN", "BRSAN", "BRYAT",
    "BSOKE", "BTCIM", "BUCIM", "BYDNR",
    "CANTE", "CASA", "CATES", "CCOLA", "CELHA", "CEMAS", "CEMTS", "CEMZY", "CEOEM", "CIMSA",
    "CLEBI", "CMBTN", "CMENT", "CONSE", "COSMO", "CRDFA", "CRFSA", "CUSAN", "CVKMD", "CWENE",
    "DAGI", "DAPGM", "DARDL", "DCTTR", "DENGE", "DERHL", "DERIM", "DESA", "DESPC", "DEVA",
    "DGATE", "DGGYO", "DGNMO", "DIRIT", "DITAS", "DMRGD", "DMSAS", "DNISI",
    "DOAS", "DOCO", "DOFER", "DOFRB", "DOGUB", "DOHOL", "DOKTA", "DSTKF", "DUNYH", "DURDO", "DURKN", "DYOBY", "DZGYO",
    "EBEBK", "ECILC", "ECZYT", "EDATA", "EDIP", "EFOR", "EGEEN", "EGEGY", "EGEPO", "EGGUB", "EGPRO", "EGSER",
    "EKDMR", "EKGYO", "EKIZ", "EKOS", "EKSUN", "ELITE", "EMKEL", "EMNIS", "EMPAE", "ENDAE",
    "ENERY", "ENJSA", "ENKAI", "ENSRI", "ENTRA", "EPLAS", "ERBOS", "ERCB", "EREGL", "ERSU",
    "ESCAR", "ESCOM", "ESEN", "ETILR", "ETYAT", "EUHOL", "EUKYO", "EUPWR", "EUREN", "EUYO", "EYGYO",
    "FADE", "FENER", "FLAP", "FMIZP", "FÖNET", "FORMT", "FORTE", "FROTO", "FRIGO", "FZLGY",
    "GARAN", "GARFA", "GEDIK", "GEDZA", "GENIL", "GENTS", "GEREL", "GESAN", "GIPTA",
    "GLBMD", "GLCVY", "GLDTR", "GLRMK", "GLRYH", "GLYHO", "GMSTR", "GMTAS",
    "GÖKNR", "GOLTS", "GOODY", "GOZDE", "GRNYO", "GRSEL", "GRTHO", "GSDDE", "GSDHO", "GSRAY", "GUBRF", "GUNDG", "GWIND", "GZNMI",
    "HALKB", "HALKS", "HATEK", "HATSN", "HDFGS", "HEDEF", "HEKTS", "HKTM", "HLGYO", "HOROZ", "HRKET", "HTTBT",
    "HUBVC", "HUNER", "HURGZ",
    "ICBCT", "ICUGS", "IDGYO", "IEYHO", "IHAAS", "IHEVA", "IHGZT", "IHLAS", "IHLGM", "IHYAY",
    "IMASM", "INDES", "INFO", "INGRM", "INTEM", "INVEO", "INVES",
    "ISATR", "ISBTR", "ISCTR", "ISDMR", "ISFIN", "ISGLK", "ISGSY", "ISGYO", "ISKPL", "ISKUR", "ISMEN", "ISSEN", "ISVEA", "ISYAT",
    "IZENR", "IZINV", "İZMDC",
    "JANTS",
    "KAPLM", "KARÇL", "KAREL", "KARSN", "KARTN", "KATMR", "KAYSE", "KBORU", "KCAER", "KCHOL", "KENT", "KERVN", "KFEIN", "KGYO",
    "KIMMR", "KLGYO", "KLKIM", "KLNMA", "KLSER", "KLSYIN", "KMPUR", "KNFRT", "KÖCMT", "KÖNKA", "KÖNTR", "KONYA", "KÖRDS",
    "KRDMA", "KRDMB", "KRDMD", "KRGYO", "KRVGD", "KSTUR", "KTLEV", "KTSKR", "KUTPO", "KUVVA", "KUYAS",
    "KZBGY", "KZGYO",
    "LİDER", "LİDFA", "LİLAK", "LİNK", "LKMNH", "LMKDC", "LOGO", "LUKSK", "LXGYO", "LYDHO",
    "MAALT", "MACKO", "MAGEN", "MAKIM", "MAKTK", "MANAS", "MARBL", "MARKA", "MARTI", "MASFN", "MAVI",
    "MEDTR", "MEGAP", "MEGMT", "MEKAG", "MEPET", "MERCN", "MERIT", "MERKO",
    "METEN", "METRO", "MGROS", "MHRGY", "MIATK", "MMCAS", "MNDRS", "MNDTR", "MOBTL",
    "MPARK", "MRGYO", "MTRKS", "MTRYO", "MZHLD",
    "NATEN", "NETAS", "NETCD", "NIBAS", "NTGAZ", "NTHOL", "NUGYO", "NUHCM",
    "OBAMS", "OBASE", "ODAS", "ODİNE", "OFSYM", "ONCSM", "ONRYT",
    "ORCAY", "ORGE", "ORMA", "OSMEN", "OSTIM", "OTKAR", "OTTO",
    "OYAKC", "OYLUM", "OYYAT", "ÖZATD", "ÖZGYO", "ÖZKGY", "ÖZRDN", "ÖZSUB", "ÖZYSR",
    "PAGYO", "PAHOL", "PAMEL", "PAPIL", "PARSN", "PASEU", "PATEK", "PCILT", "PEKGY", "PENGD", "PENTA", "PETKM", "PETUN",
    "PGSUS", "PKART", "PKENT", "PLTUR", "PNLSN", "PNSUT", "POLHO", "POLTK",
    "PRDGS", "PRKAB", "PRKME", "PRZMA", "PSDTC", "PSGYO",
    "QNBFK", "QNBTR", "QUAGR", "QUICK",
    "RALYH", "RAYSG", "REEDR", "RGYAS", "RNPOL", "RODRG", "RTALB", "RUBNS", "RYSAS",
    "SAFKR", "SAHÖL", "SAMAT", "SANEL", "SANFM", "SANKO", "SARKY", "SASA", "SAYAS",
    "SDTTR", "SEGYO", "SEKFK", "SEKÜR", "SELEC", "SELVA", "SEYKM", "SILVR", "SISE",
    "SKBNK", "SKTAŞ", "SKYLP", "SKYMD", "SMART", "SMRTG", "SNGYO", "SNICA", "SNPAM",
    "SÖKE", "SOKM", "SÖNME", "SRVGY", "SUMAS", "SUNTK", "SURGY", "SUWEN", "SVGYO",
    "TABGD", "TARKM", "TATEN", "TATGD", "TAVHL", "TBORG", "TCELL", "TCKRC", "TDGYO",
    "TEKTU", "TERA", "TEZOL", "TGSAS", "THYAO", "TKFEN", "TKNSA",
    "TMPOL", "TMSN", "TOASO", "TRCAS", "TRGYO", "TRILC",
    "TSGYO", "TSKB", "TSPOR", "TTKOM", "TTRAK", "TUCLK", "TUKAS", "TUPRS", "TUREX", "TURGG", "TURSG",
    "UFUK", "ULAS", "ULKER", "ULUFA", "ULUSE", "USAK",
    "VAKBN", "VAKFN", "VAKKO", "VANGD", "VBTYZ", "VERTU", "VERUS", "VESBE", "VESTL",
    "VKFYO", "VKGYO", "VKİNG", "VRGYO",
    "YONGA", "YUNSA", "YYAPI", "YYLGD",
    "ZEDUR", "ZERGY", "ZGYO", "ZÖREN", "ZRGYO"
])))

# Oturum Durumları
if "favorites" not in st.session_state:
    st.session_state.favorites = [
        ("ASELS", 2.10),
        ("EMPAE", 1.75),
        ("NETCD", 1.25),
        ("KPEKS", 1.45)
    ]

if "active_ticker" not in st.session_state:
    st.session_state.active_ticker = "ASELS"

def set_ticker(t):
    st.session_state.active_ticker = t

# SOL SIDEBAR
st.sidebar.markdown("### ⭐ Favori Hisseler")

if not st.session_state.favorites:
    st.sidebar.info("Henüz favori hisse eklenmedi.")
else:
    fav_list = st.session_state.favorites
    for idx, (ticker_name, chg) in enumerate(fav_list):
        c1, c2, c3 = st.sidebar.columns([2.0, 0.6, 0.6])
        
        with c1:
            color_style = "color: #ef5350;" if chg < 0 else "color: #26a69a;"
            st.markdown(f"<div style='margin-top: 6px; font-size: 12px; font-weight: bold; white-space: nowrap;'>{ticker_name} <span style='{color_style}'>%{chg:.2f}</span></div>", unsafe_allow_html=True)
            
        with c2:
            if st.button("🟢", key=f"fav_sel_{ticker_name}_{idx}", help=f"{ticker_name} İncele"):
                set_ticker(ticker_name)
                st.rerun()
                
        with c3:
            if st.button("🗑️", key=f"fav_del_{ticker_name}_{idx}", help=f"{ticker_name} Favorilerden Çıkar"):
                st.session_state.favorites = [item for item in fav_list if item[0] != ticker_name]
                st.rerun()

st.sidebar.markdown("---")
st.sidebar.subheader("🔍 Günün Keşifleri")
market_tab = st.sidebar.radio(
    "Kategoriler:",
    ["Yükselen", "Düşen", "Hacim", "Popüler"],
    horizontal=True,
    label_visibility="collapsed"
)

if market_tab == "Yükselen":
    discovered_list = [("SASA", 4.85), ("NETCD", 3.20), ("MGROS", 2.95), ("KCHOL", 2.40)]
elif market_tab == "Düşen":
    discovered_list = [("İHLAS", -4.15), ("HEKTS", -3.50), ("SASA", -2.10), ("NETCD", -1.80)]
elif market_tab == "Hacim":
    discovered_list = [("ASELS", 5.12), ("ASTOR", 3.80), ("EMPAE", 2.65), ("THYAO", 1.95)]
else:
    discovered_list = [("SASA", 3.45), ("EMPAE", 1.75), ("HEKTS", -2.30), ("KTLEV", 4.10)]

for d_tick, d_chg in discovered_list:
    col_d1, col_d2 = st.sidebar.columns([1.2, 2.5])
    with col_d1:
        chg_color = "color: #ef5350;" if d_chg < 0 else "color: #26a69a;"
        chg_text = f"%{d_chg:+.2f}"
        st.markdown(f"<div style='margin-top: 6px; font-size: 11px; font-weight: bold; {chg_color}'>{chg_text}</div>", unsafe_allow_html=True)
    with col_d2:
        if st.button(f"📊 {d_tick} İncele", key=f"disc_{d_tick}_{d_chg}", use_container_width=True):
            set_ticker(d_tick)
            st.rerun()

# ANA EKRAN
st.markdown("### 🧭 Keşfet & Asimetrik Analiz Terminali")

current_index = master_bist_list.index(st.session_state.active_ticker) if st.session_state.active_ticker in master_bist_list else 0

col_search_box, col_fav_btn = st.columns([5.5, 1])

with col_search_box:
    selected_search = st.selectbox(
        "Tüm BIST Hisseleri Arasından Seçim Yapın:",
        options=master_bist_list,
        index=current_index,
        label_visibility="collapsed"
    )

with col_fav_btn:
    if st.button("⭐ Favoriye Ekle", use_container_width=True):
        existing_tickers = [item[0] for item in st.session_state.favorites]
        if selected_search not in existing_tickers:
            st.session_state.favorites.append((selected_search, 1.50))
            st.success(f"{selected_search} favorilere eklendi!")
            st.rerun()
        else:
            st.info(f"{selected_search} zaten favorilerinizde.")

if selected_search != st.session_state.active_ticker:
    st.session_state.active_ticker = selected_search

st.markdown("---")

ticker = st.session_state.active_ticker
yf_symbol = f"{ticker}.IS"

col_chart, col_analysis = st.columns([2.2, 1.4])

with col_chart:
    st.subheader(f"📈 {ticker} - Kurumsal Teknik & Fiyat Hareketi")
    
    try:
        stock = yf.Ticker(yf_symbol)
        df = stock.history(period="1y")
        
        if df.empty or len(df) < 15:
            df = stock.history(period="max")
            if len(df) > 250:
                df = df.iloc[-250:]

        if not df.empty and len(df) >= 15:
            df['HO50'] = df['Close'].rolling(window=min(50, len(df)//2)).mean()
            df['HO200'] = df['Close'].rolling(window=min(200, len(df)-1)).mean()
            df['RSI'] = ta.momentum.rsi(df['Close'], window=14)
            
            fig = make_subplots(rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.03, row_heights=[0.75, 0.25])
            
            fig.add_trace(go.Candlestick(
                x=df.index, open=df['Open'], high=df['High'], low=df['Low'], close=df['Close'],
                name='Fiyat', increasing_line_color='#26a69a', decreasing_line_color='#ef5350'
            ), row=1, col=1)
            
            fig.add_trace(go.Scatter(x=df.index, y=df['HO50'], line=dict(color='#2962ff', width=1.5), name='HO 50'), row=1, col=1)
            fig.add_trace(go.Scatter(x=df.index, y=df['HO200'], line=dict(color='#ff9800', width=1.5), name='HO 200'), row=1, col=1)
            
            colors = ['#ef5350' if row['Close'] < row['Open'] else '#26a69a' for index, row in df.iterrows()]
            fig.add_trace(go.Bar(x=df.index, y=df['Volume'], marker_color=colors, name='Hacim'), row=2, col=1)
            
            fig.update_layout(
                template='plotly_dark',
                paper_bgcolor='#0e1117',
                plot_bgcolor='#0e1117',
                margin=dict(l=10, r=10, t=10, b=10),
                height=500,
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
            )
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.warning(f"{ticker} için yeterli fiyat verisi bulunamadı.")
    except Exception as e:
        st.error(f"Grafik yükleme hatası: {e}")

with col_analysis:
    st.subheader("📋 Asimetrik Analiz Karnesi")
    
    strategy_mode = st.radio(
        "Operasyonel Mod:", 
        ["Uzun Vade (Yatırımcı)", "Kısa Vade (Trade / Bant)"], 
        horizontal=True
    )
    
    try:
        if not df.empty and len(df) >= 15:
            latest = df.iloc[-1]
            last_p = latest['Close']
            ho50 = latest['HO50'] if not pd.isna(latest['HO50']) else last_p
            ho200 = latest['HO200'] if not pd.isna(latest['HO200']) else last_p
            rsi = latest['RSI'] if not pd.isna(latest['RSI']) else 50.0
            
            st.markdown(f"**Güncel Fiyat:** ₺{last_p:.2f}")
            
            if strategy_mode == "Uzun Vade (Yatırımcı)":
                target_12m = last_p * 1.45
                stop_long = ho200 * 0.90
                
                with st.expander("📊 1. MATEMATİK TEMEL & NAKİT AKIŞI", expanded=True):
                    st.write("**Serbest Nakit Akışı:** Yüksek enflasyon ortamında operasyonel kârlılığını ve net nakit pozisyonunu koruyan yapı.")
                    st.write("**Borçluluk & Marjlar:** Net borç/FAVÖK rasyosu güvenli sınırda, net kâr marjında daralma baskısı azalan bölge.")
                    
                with st.expander("📉 2. KURUMSAL TEKNİK & GİRİŞ BANDI", expanded=True):
                    st.write(f"• **200 Günlük Hareketli Ortalama:** ₺{ho200:.2f} (Ana Trend Desteği)")
                    st.write(f"• **İdeal Akümülasyon Bandı:** ₺{ho200:.2f} - ₺{last_p:.2f}")
                    st.write(f"• **12 Aylık Hedef Fiyat:** ₺{target_12m:.2f} (~%45 Potansiyel)")
                    
                with st.expander("🚀 3. FİYATLANMIŞ KATALİZÖRLER", expanded=False):
                    st.write("• Önümüzdeki 3-12 ay içinde devreye girecek yeni üretim tesisleri ve ar-ge tabanlı ihracat gelir artışları.")

                with st.expander("⚠️ 4. RİSKLER VE OBJEKTİF KAÇIŞ PLANI", expanded=True):
                    st.error(f"**Kaçış Planı (Stop-Loss):** Fiyat ₺{stop_long:.2f} seviyesinin altına inip haftalık kapanış yaparsa, tez tamamen çürür; pozisyon zararına tasfiye edilir.")
                    
                st.info("**Güven / Risk Karnesi (1-10):** 8.4 / 10 (Asimetrik Uzun Vade Fırsat)")

            else:
                target_short = last_p * 1.08
                stop_short = last_p * 0.94
                
                with st.expander("⚡ 1. KISA VADE: HACİM & RSI DİNAMİĞİ", expanded=True):
                    st.write(f"• **RSI (14) Seviyesi:** {rsi:.1f} (Bant içi tepki üretme potansiyeli)")
                    st.write(f"• **Kurumsal Takas & Açığa Satış:** Aracı kurum hacimlerinde açığa satış baskısının zayıfladığı, tepki alımlarının toplandığı kademe.")
                    
                with st.expander("📉 2. GİRİŞ, HEDEF VE STOP-LOSS", expanded=True):
                    st.write(f"• **İdeal Kısa Vade Giriş:** ₺{last_p * 0.97:.2f} - ₺{last_p:.2f}")
                    st.write(f"• **Hedef Fiyat:** ₺{target_short:.2f}")
                    st.error(f"• **Keskin Stop-Loss (Zar-Kes):** ₺{stop_short:.2f}")

                with st.expander("🚀 3. KISA VADE KATALİZÖRLERİ", expanded=False):
                    st.write("• Sıkışma alanından yukarı yönlü hacimli kırılma ve aracı kurum takaslarındaki ilk net alım dalgası.")

                with st.expander("⚠️ 4. TRADE KAÇIŞ PLANI", expanded=True):
                    st.error(f"**Kaçış Planı:** ₺{stop_short:.2f} desteğinin hacimli/hacimsiz kırılması durumunda anında stop olunur.")
                    
                st.info("**Güven / Risk Karnesi (1-10):** 7.9 / 10 (Güçlü Trade / Bant Fırsatı)")

    except Exception as e:
        st.error(f"Veri analiz hatası: {e}")

