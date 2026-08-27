import yfinance as yf
import plotly.graph_objects as go
import pandas as pd
import datetime

def fetch_data():
    """Fetches historical stock data using yfinance."""
    start_date = "2023-01-01"
    end_date = "2026-04-30"
    
    hdfc_ticker = yf.Ticker("HDFCBANK.NS")
    hdfc = hdfc_ticker.history(start=start_date, end=end_date)
    
    nifty_ticker = yf.Ticker("^NSEI")
    nifty = nifty_ticker.history(start=start_date, end=end_date)
    
    return hdfc, nifty

def create_stock_chart(hdfc_data):
    """Generates the interactive time-series line chart for the stock crash."""
    fig = go.Figure()
    
    if not hdfc_data.empty:
        fig.add_trace(go.Scatter(
            x=hdfc_data.index, 
            y=hdfc_data['Close'], 
            mode='lines', 
            name='HDFC Bank', 
            line=dict(color='#004c8f', width=2.5) # HDFC Blue
        ))
        
        try:
            crash_window = hdfc_data.loc['2026-03-19':'2026-03-31']
            if not crash_window.empty:
                crash_y = crash_window['Close'].min()
            else:
                crash_y = hdfc_data['Close'].iloc[-1]
        except Exception:
            crash_y = hdfc_data['Close'].min()
            
        fig.add_vline(x="2026-03-19", line_width=2, line_dash="dash", line_color="#e11b22") # HDFC Red
        
        fig.add_annotation(
            x="2026-03-19", 
            y=crash_y, 
            text="Mar 19: 8.7% Drop<br>Atanu Chakraborty Resigns", 
            showarrow=True, 
            arrowhead=1, 
            ax=-30, 
            ay=-70, 
            bgcolor="white",
            bordercolor="#e11b22",
            borderwidth=1,
            font=dict(color="#e11b22", size=13, family="Poppins")
        )

    fig.update_layout(
        title=dict(text="Market Impact: The 2026 Sell-off", font=dict(family="Poppins", size=18, color="#333")),
        xaxis_title="Date",
        yaxis_title="Stock Price (INR)",
        template="plotly_white",
        margin=dict(l=20, r=20, t=50, b=20),
        hovermode="x unified",
        font=dict(family="Poppins", color="#333"),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig.to_html(full_html=False, include_plotlyjs='cdn')

def create_nim_chart():
    """Generates the comparative bar chart for NIM compression."""
    categories = ['HDFC (Pre-Merger)', 'HDFC (Post-Merger)']
    nim_values = [4.10, 3.35] 
    
    fig = go.Figure(data=[
        go.Bar(
            name='NIM (%)', 
            x=categories, 
            y=nim_values, 
            marker_color=['#004c8f', '#e11b22'], # HDFC Blue and HDFC Red
            text=nim_values,
            textposition='auto',
            texttemplate='%{y:.2f}%',
            textfont=dict(family="Poppins", size=14, color="white")
        )
    ])
    
    fig.update_layout(
        title=dict(text="Net Interest Margin (NIM) Compression", font=dict(family="Poppins", size=18, color="#333")),
        yaxis_title="NIM (%)",
        template="plotly_white",
        margin=dict(l=20, r=20, t=50, b=20),
        yaxis=dict(range=[0, 5]),
        font=dict(family="Poppins", color="#333"),
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)'
    )
    
    return fig.to_html(full_html=False, include_plotlyjs=False)

def generate_html(stock_html, nim_html):
    """Wraps content and plots into a Strategic Intelligence Dossier HTML template."""
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Strategic Intelligence Dossier: HDFC Bank</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
        body {{ 
            font-family: 'Poppins', sans-serif; 
            background-color: #f4f7f9; 
            color: #333333; 
            margin: 0;
            padding: 0;
        }}
        
        /* Hero Section */
        .hero-section {{
            position: relative;
            min-height: 90vh;
            background: linear-gradient(135deg, rgba(0,25,51,0.92) 0%, rgba(0,0,0,0.95) 100%), url('case_study_hero.jfif') center/cover no-repeat;
            display: flex;
            align-items: center;
            justify-content: center;
            padding: 4rem 2rem;
            overflow: hidden;
            text-align: center;
        }}
        .dossier-accent {{
            display: inline-flex;
            align-items: center;
            color: #60a5fa;
            font-size: 0.875rem;
            font-weight: 700;
            letter-spacing: 0.15em;
            margin-bottom: 2rem;
            text-transform: uppercase;
        }}
        .dossier-accent::before, .dossier-accent::after {{
            content: '';
            width: 40px;
            height: 2px;
            background-color: #60a5fa;
            margin: 0 16px;
        }}
        .hero-title {{
            font-size: clamp(3rem, 5vw, 4.5rem);
            font-weight: 800;
            line-height: 1.1;
            margin-bottom: 1.5rem;
            color: #ffffff;
            letter-spacing: -0.02em;
        }}
        .hero-title span {{
            color: #60a5fa;
        }}
        .hero-subtitle {{
            font-size: clamp(1.2rem, 2vw, 1.5rem);
            color: #e2e8f0;
            font-weight: 300;
            max-width: 800px;
            line-height: 1.6;
            margin: 0 auto;
        }}

        /* Consulting Slide Cards */
        .slide-card {{
            background: #ffffff;
            border-radius: 0.5rem;
            box-shadow: 0 10px 40px -10px rgba(0, 0, 0, 0.05);
            padding: 3.5rem;
            margin-bottom: 2.5rem;
            border-top: 5px solid #004c8f;
        }}
        .slide-card.red-border {{
            border-top: 5px solid #e11b22;
        }}
        
        .hdfc-blue {{ color: #004c8f; }}
        .hdfc-red {{ color: #e11b22; }}
        
        .plotly-graph-div {{ margin: 0 auto; }}
        
        .clearfix::after {{
            content: "";
            clear: both;
            display: table;
        }}
    </style>
</head>
<body>

    <!-- Hero Section -->
    <section class="hero-section">
        <div class="max-w-5xl mx-auto w-full relative z-10 flex flex-col items-center">
            <div class="dossier-accent">Strategic Intelligence Dossier</div>
            <h1 class="hero-title">HDFC Bank:<br><span>Defending the NIM Fortress</span></h1>
            <p class="hero-subtitle">A Strategic Blueprint for Post-Merger CASA Mobilization & Digital Ecosystem Scaling.</p>
        </div>
    </section>

    <!-- Main Content -->
    <main class="max-w-5xl mx-auto px-4 py-12">
        
        <!-- Author & Metadata Card -->
        <div class="bg-white rounded-xl shadow-md border-t-4 border-[#004c8f] p-8 mb-12 flex flex-col md:flex-row items-center justify-between gap-6">
            <div>
                <h3 class="font-bold text-2xl text-[#333] tracking-tight">Murali Karthik Kuchan</h3>
                <p class="text-sm text-gray-500 font-medium mt-1">Engineering Design, Indian Institute of Technology (IIT) Madras</p>
            </div>
            <a href="https://www.linkedin.com/in/muralikarthikkuchan" target="_blank" 
               class="inline-flex items-center justify-center px-6 py-3 bg-[#004c8f] hover:bg-[#00386b] text-white text-sm font-bold rounded shadow transition duration-200 whitespace-nowrap">
                <svg class="w-5 h-5 mr-2" fill="currentColor" viewBox="0 0 24 24"><path d="M19 0h-14c-2.761 0-5 2.239-5 5v14c0 2.761 2.239 5 5 5h14c2.762 0 5-2.239 5-5v-14c0-2.761-2.238-5-5-5zm-11 19h-3v-11h3v11zm-1.5-12.268c-.966 0-1.75-.79-1.75-1.764s.784-1.764 1.75-1.764 1.75.79 1.75 1.764-.783 1.764-1.75 1.764zm13.5 12.268h-3v-5.604c0-3.368-4-3.113-4 0v5.604h-3v-11h3v1.765c1.396-2.586 7-2.777 7 2.476v6.759z"/></svg>
                Connect on LinkedIn
            </a>
        </div>
        
        <!-- Executive Summary -->
        <section class="slide-card">
            <h2 class="text-3xl font-bold hdfc-blue mb-6 tracking-tight">Executive Summary</h2>
            <p class="text-[#333] leading-relaxed text-xl font-light">
                The recent crisis surrounding HDFC Bank has culminated in a staggering <strong class="font-semibold text-gray-900">$17 billion wipeout</strong> in market capitalization, sending profound shockwaves across the Indian financial sector. Historically lauded for its bulletproof risk management and consistent compounding, the institution is now navigating a multi-layered crisis. Triggered by sudden leadership exits and compounded by structural liquidity constraints following its historic merger with HDFC Ltd., the bank is facing unprecedented turbulence. This diagnostic report deconstructs the anatomy of the crisis across three critical dimensions: governance, merger mechanics, and regulatory liquidity burdens.
            </p>
        </section>

        <!-- The Spark -->
        <section class="slide-card red-border clearfix">
            <h2 class="text-3xl font-bold hdfc-blue tracking-tight mb-8">The Spark: Atanu Chakraborty's Resignation</h2>
            
            <img src="atanu_chakraborty.jfif" alt="Atanu Chakraborty" class="w-40 h-40 rounded-full object-cover float-left mr-10 mb-4 border-4 border-[#f4f7f9] shadow-lg" onerror="this.style.display='none';">
            
            <p class="text-[#444] leading-relaxed mb-4 text-lg">
                On March 18, 2026, the market was jolted by the sudden resignation of Chairman Atanu Chakraborty. His departure statement, explicitly citing <strong class="font-semibold text-gray-900">"values and ethics,"</strong> catalyzed immediate panic among institutional investors who traditionally priced HDFC Bank at a premium for its pristine governance structure.
            </p>
            <p class="text-[#444] leading-relaxed text-lg">
                The fallout was swift and brutal. The following day, March 19, the stock plummeted by <strong class="hdfc-red font-bold text-xl">8.7%</strong>—one of its sharpest single-day declines in history. This event acted as the spark that ignited smoldering concerns regarding the bank's underlying structural health, shifting the narrative from a temporary earnings blip to a systemic governance issue.
            </p>
        </section>

        <!-- Market Impact Chart -->
        <section class="slide-card">
            <div class="w-full overflow-hidden">
                {stock_html}
            </div>
        </section>

        <!-- Layer 1 -->
        <section class="slide-card">
            <h2 class="text-3xl font-bold hdfc-blue tracking-tight mb-8">Layer 1: The Credit Suisse AT1 Bonds</h2>
            
            <p class="text-[#444] leading-relaxed mb-6 text-lg">
                Beneath the surface of the leadership exit lies a complex international entanglement. HDFC Bank's Dubai branch had aggressively marketed high-risk <strong class="font-semibold text-gray-900">Additional Tier 1 (AT1) perpetual bonds</strong> to Non-Resident Indians (NRIs). Packaged as safe, high-yield investments offering up to 13% returns, these instruments were heavily pushed to high-net-worth clients seeking yield in a volatile global environment.
            </p>
            <div class="bg-red-50 border-l-4 border-[#e11b22] p-6 mb-6">
                <p class="text-[#e11b22] font-semibold mb-2">The Contagion Effect</p>
                <p class="text-[#444] leading-relaxed">
                    The structural flaw in this strategy was exposed when UBS orchestrated the emergency takeover of Credit Suisse. In an unprecedented move, the Swiss regulator FINMA ordered the <strong class="font-bold">complete write-down of Credit Suisse AT1 bonds to zero</strong>, entirely wiping out bondholders while preserving some equity value.
                </p>
            </div>
            <p class="text-[#444] leading-relaxed text-lg">
                For HDFC Bank, the reputational damage was immense. NRI clients, who believed they were investing in secure, bank-backed instruments, faced total capital erosion. The resulting litigation threats, severe loss of trust in the critical NRI segment, and potential regulatory scrutiny over misselling practices in the Dubai branch added a toxic layer of contingent liability and brand dilution just as the bank desperately needed stability.
            </p>
        </section>

        <!-- Layer 2 -->
        <section class="slide-card">
            <h2 class="text-3xl font-bold hdfc-blue tracking-tight mb-8">Layer 2: The Merger & NIM Compression</h2>
            
            <p class="text-[#444] leading-relaxed mb-6 text-lg">
                The most significant structural headwind is the direct consequence of the highly anticipated 2023 merger between HDFC Bank and its parent, HDFC Ltd. While pitched as a synergistic powerhouse combining mortgage origination with retail banking, the mathematical reality of the balance sheet integration proved incredibly harsh.
            </p>
            
            <div class="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
                <div class="bg-gray-50 p-6 rounded-lg border border-gray-200">
                    <h4 class="font-bold hdfc-blue mb-3 text-lg">The Liability Mismatch</h4>
                    <p class="text-[#444] leading-relaxed">
                        Historically, HDFC Bank's profitability engine was built on a robust base of <strong class="font-semibold">Current Account Savings Account (CASA) deposits</strong>, costing a mere <strong class="text-[#004c8f] font-bold">2-3%</strong>. Inheriting HDFC Ltd.'s massive, long-tenure home loan book drastically altered this profile.
                    </p>
                </div>
                <div class="bg-gray-50 p-6 rounded-lg border border-gray-200">
                    <h4 class="font-bold hdfc-red mb-3 text-lg">The Cost of Capital Spike</h4>
                    <p class="text-[#444] leading-relaxed">
                        To plug the liquidity gap, the bank was forced into wholesale funding and aggressive retail <strong class="font-semibold">Fixed Deposit (FD) mobilization</strong>, where costs range from <strong class="hdfc-red font-bold">6-7%</strong>. This fundamental mismatch devastated core profitability.
                    </p>
                </div>
            </div>

            <div class="w-full overflow-hidden mb-6">
                {nim_html}
            </div>
            
            <p class="text-[#444] leading-relaxed text-lg">
                Consequently, the Net Interest Margin (NIM) experienced severe compression, plummeting from a pre-merger high of <strong class="font-bold text-[#004c8f]">~4.1%</strong> to a concerning <strong class="font-bold hdfc-red">3.35%</strong>. This margin deterioration fundamentally altered the bank's earnings trajectory, prompting severe institutional downgrades.
            </p>
        </section>

        <!-- Layer 3 -->
        <section class="slide-card">
            <h2 class="text-3xl font-bold hdfc-blue tracking-tight mb-8">Layer 3: The CRR & SLR Regulatory Burden</h2>
            
            <p class="text-[#444] leading-relaxed mb-6 text-lg">
                Exacerbating the margin squeeze was the sudden imposition of stringent banking regulations on the formerly exempt mortgage book. As a Non-Banking Financial Company (NBFC), HDFC Ltd. operated without the burden of <strong class="font-semibold text-gray-900">Cash Reserve Ratio (CRR)</strong> or <strong class="font-semibold text-gray-900">Statutory Liquidity Ratio (SLR)</strong> obligations. 
            </p>
            <div class="bg-blue-50 border-l-4 border-[#004c8f] p-6 mb-6">
                <p class="text-[#444] leading-relaxed">
                    Post-merger, the combined entity had to immediately comply with banking norms on the inherited liabilities. Overnight, approximately <strong class="font-bold hdfc-red">21% of all new deposits (3% CRR + 18% SLR)</strong> had to be parked in low-yielding government securities or idle cash with the RBI. This effectively locked up billions in idle capital.
                </p>
            </div>
            <p class="text-[#444] leading-relaxed text-lg">
                The immediate consequence was a severe liquidity crunch, highlighted by the <strong class="font-semibold text-gray-900">Loan-to-Deposit Ratio (LDR) spiking dangerously to 110%</strong>—well above the RBI's comfort zone. This forced normalization severely restricted the bank's ability to grow its high-margin unsecured loan book, placing a hard ceiling on near-term growth.
            </p>
        </section>

        <!-- Strategic Recommendations -->
        <section class="bg-[#002f59] text-white p-12 rounded-xl shadow-2xl mt-16 mb-8 relative overflow-hidden">
            <!-- decorative background elements -->
            <div class="absolute top-0 right-0 w-64 h-64 bg-[#004c8f] rounded-full filter blur-3xl opacity-30 -mr-20 -mt-20"></div>
            
            <h2 class="text-3xl font-bold mb-10 flex items-center border-b border-blue-800 pb-6 relative z-10">
                <svg class="w-8 h-8 mr-4 text-blue-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2m-6 9l2 2 4-4"></path></svg>
                Strategic Recommendations
            </h2>
            
            <div class="space-y-8 relative z-10">
                
                <div class="flex items-start bg-[rgba(255,255,255,0.05)] p-8 rounded-lg border border-[rgba(255,255,255,0.1)] backdrop-blur-sm">
                    <div class="flex-shrink-0 flex items-center justify-center w-14 h-14 rounded bg-[#60a5fa] text-[#001933] text-2xl font-bold mr-8 shadow-lg">1</div>
                    <div>
                        <h3 class="text-2xl font-bold mb-3 text-white">Aggressive CASA Revitalization</h3>
                        <p class="text-blue-100 leading-relaxed text-lg font-light">To reverse NIM compression, HDFC must immediately pivot from expensive FD mobilization back to its roots. The bank should aggressively target corporate salary accounts through bundled API banking offerings for SMEs and large corporates, capturing low-cost, sticky deposits (2-3% cost).</p>
                    </div>
                </div>
                
                <div class="flex items-start bg-[rgba(255,255,255,0.05)] p-8 rounded-lg border border-[rgba(255,255,255,0.1)] backdrop-blur-sm">
                    <div class="flex-shrink-0 flex items-center justify-center w-14 h-14 rounded bg-[#60a5fa] text-[#001933] text-2xl font-bold mr-8 shadow-lg">2</div>
                    <div>
                        <h3 class="text-2xl font-bold mb-3 text-white">Securitization & Asset-Light Strategy</h3>
                        <p class="text-blue-100 leading-relaxed text-lg font-light">To organically correct the LDR imbalance without choking high-margin loan growth, HDFC must accelerate the securitization of its inherited prime mortgage book. Selling down blocks of housing loans will free up regulatory capital, instantly improve LDR, and relieve CRR/SLR burdens.</p>
                    </div>
                </div>
                
                <div class="flex items-start bg-[rgba(255,255,255,0.05)] p-8 rounded-lg border border-[rgba(255,255,255,0.1)] backdrop-blur-sm">
                    <div class="flex-shrink-0 flex items-center justify-center w-14 h-14 rounded bg-[#60a5fa] text-[#001933] text-2xl font-bold mr-8 shadow-lg">3</div>
                    <div>
                        <h3 class="text-2xl font-bold mb-3 text-white">Global Wealth Management Governance</h3>
                        <p class="text-blue-100 leading-relaxed text-lg font-light">To contain the fallout from the AT1 bond crisis, the board must institute an independent audit of global wealth management practices in Dubai. Transparently addressing concerns and overhauling sales incentives will be critical to restoring the historical trust premium.</p>
                    </div>
                </div>
                
            </div>
        </section>
    </main>
    
    <footer class="text-center text-gray-400 text-sm pb-10 pt-6">
        <p>&copy; 2026 Strategic Intelligence Advisory. Highly Confidential Diagnostic Report.</p>
    </footer>

</body>
</html>"""
    
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print("Successfully generated 'index.html' with simplified clean headers and dedicated author card.")

if __name__ == "__main__":
    print("Fetching financial data from Yahoo Finance...")
    hdfc_data, nifty_data = fetch_data()
    
    print("Generating interactive charts...")
    stock_chart_html = create_stock_chart(hdfc_data)
    nim_chart_html = create_nim_chart()
    
    print("Compiling cleanly structured Strategic Intelligence Dossier HTML...")
    generate_html(stock_chart_html, nim_chart_html)
