"""
Generates two PDFs for the ACCA Financial Management (FM) mock exam pack:

  1. ACCA_FM_Mock_Question_Paper.pdf
  2. ACCA_FM_Mock_Answer_Booklet.pdf

Reuses the pure-Python PDF engine from generate_pdf.py (PDFBuilder, Block,
write_pdf) so no third-party dependencies are required.
"""

from generate_pdf import PDFBuilder, Block, write_pdf, CONTENT_W


# ------------------------------------------------------------------
# Helpers
# ------------------------------------------------------------------
def H1(t): return Block("h1", t)
def H2(t): return Block("h2", t)
def H3(t): return Block("h3", t)
def P(t):  return Block("p", t)
def S(t):  return Block("small", t)
def U(t):  return Block("bullet", t)
def BR():  return Block("spacer", "8")
def PB():  return Block("pagebreak")
def RULE(): return Block("rule")
def TBL(rows, widths, header=True):
    return Block("table", rows=rows, col_widths=widths, header=header)


# ------------------------------------------------------------------
# QUESTION PAPER
# ------------------------------------------------------------------
def build_question_paper():
    B = []

    # ---------- Cover ----------
    B.append(H1("ACCA Financial Management (FM)"))
    B.append(H2("Full-Length Mock Examination - Paper Pack"))
    B.append(P(
        "Time allowed: 3 hours and 15 minutes (15 minutes reading and planning, "
        "3 hours computer-based equivalent writing time). Total marks: 100. "
        "Pass mark: 50%. This mock follows the current ACCA FM syllabus and "
        "examination format."))
    B.append(S(
        "This paper is divided into THREE sections. ALL questions are compulsory "
        "and MUST be attempted. Formulae sheet, present value tables, annuity "
        "tables and standard normal distribution tables are provided at the back "
        "of the question paper as per ACCA convention."))
    B.append(RULE())

    # ---------- Instructions ----------
    B.append(H2("Instructions to Candidates"))
    B.append(U("Section A contains 15 objective test questions, each worth 2 marks (30 marks)."))
    B.append(U("Section B contains 3 case-based scenarios, each followed by 5 objective test questions worth 2 marks each (30 marks)."))
    B.append(U("Section C contains 2 constructed-response questions of 20 marks each (40 marks)."))
    B.append(U("Workings should be shown clearly. Round monetary amounts to the nearest dollar/pound and percentages to two decimal places unless otherwise stated."))
    B.append(U("Treat all cash flows as occurring at the end of the year unless otherwise specified."))
    B.append(U("Do not write between the printed lines on this question paper."))
    B.append(BR())
    B.append(S("Suggested time allocation (mins): Section A - 54, Section B - 54, Section C - 72, plus 15 mins reading."))

    # ---------- Mark allocation summary ----------
    B.append(H3("Mark Allocation Summary"))
    B.append(TBL(rows=[
        ["Section", "Format", "Questions", "Total Marks"],
        ["A", "Objective Test (OT)", "15 x 2 marks", "30"],
        ["B", "Case-based OT (3 mini-cases)", "3 x 5 x 2 marks", "30"],
        ["C", "Constructed Response", "2 x 20 marks", "40"],
        ["", "", "TOTAL", "100"],
    ], widths=[60, 200, 130, 80]))

    B.append(PB())

    # =================================================================
    # SECTION A
    # =================================================================
    B.append(H1("Section A - Objective Test Questions"))
    B.append(S("All 15 questions are compulsory. Each is worth 2 marks. Select ONE answer from the options provided unless instructed otherwise."))
    B.append(BR())

    # ---- Q1
    B.append(H3("Question 1 (2 marks)"))
    B.append(P(
        "The primary financial objective of a not-for-profit healthcare charity is "
        "best described as:"))
    B.append(U("A. Maximising the wealth of its donors and trustees"))
    B.append(U("B. Maximising annual surpluses to be carried forward to reserves"))
    B.append(U("C. Achieving value for money in delivering services to its target beneficiaries"))
    B.append(U("D. Maximising the volume of donations received each year"))

    # ---- Q2
    B.append(H3("Question 2 (2 marks)"))
    B.append(P(
        "P Co has in issue 8% irredeemable loan notes which currently trade at $103 "
        "ex-interest per $100 nominal. Corporation tax is paid at 25%. The post-tax "
        "cost of the loan notes is closest to:"))
    B.append(U("A. 5.83%"))
    B.append(U("B. 6.18%"))
    B.append(U("C. 7.77%"))
    B.append(U("D. 8.00%"))

    # ---- Q3
    B.append(H3("Question 3 (2 marks)"))
    B.append(P("Which TWO of the following statements concerning the efficient market hypothesis (EMH) are correct?"))
    B.append(U("(1) In a semi-strong form efficient market, fundamental analysis cannot consistently produce abnormal returns."))
    B.append(U("(2) In a strong form efficient market, even insider information is reflected in share prices."))
    B.append(U("(3) Technical analysis (chartism) is most effective in a weak form efficient market."))
    B.append(U("(4) Empirical evidence consistently supports strong form efficiency in major stock exchanges."))
    B.append(U("A. (1) and (2)     B. (1) and (3)     C. (2) and (3)     D. (2) and (4)"))

    # ---- Q4
    B.append(H3("Question 4 (2 marks)"))
    B.append(P(
        "Q Co operates a Just-In-Time (JIT) inventory system. Which of the "
        "following is NOT a feature of a properly implemented JIT system?"))
    B.append(U("A. Strong long-term relationships with a small number of reliable suppliers"))
    B.append(U("B. Higher levels of safety inventory to absorb supplier delays"))
    B.append(U("C. Demand-pull production triggered by customer orders"))
    B.append(U("D. Reduced inventory holding and warehousing costs"))

    # ---- Q5
    B.append(H3("Question 5 (2 marks)"))
    B.append(P(
        "The current spot exchange rate is $1.2500/GBP1. The 3-month forward rate "
        "is quoted at a discount of $0.0150 on the dollar. The 3-month forward "
        "exchange rate is therefore:"))
    B.append(U("A. $1.2350 per GBP1"))
    B.append(U("B. $1.2450 per GBP1"))
    B.append(U("C. $1.2550 per GBP1"))
    B.append(U("D. $1.2650 per GBP1"))

    # ---- Q6
    B.append(H3("Question 6 (2 marks)"))
    B.append(P(
        "R Co is comparing two machines that perform the same function but have "
        "different lives. Machine A costs $30,000 today and lasts 5 years with no "
        "scrap value. The cost of capital is 8%. The 5-year annuity factor at 8% "
        "is 3.993. The Equivalent Annual Cost (EAC) of Machine A is closest to:"))
    B.append(U("A. $5,995"))
    B.append(U("B. $6,894"))
    B.append(U("C. $7,513"))
    B.append(U("D. $9,375"))

    # ---- Q7
    B.append(H3("Question 7 (2 marks)"))
    B.append(P(
        "S Co has the following working capital data: inventory days 60; receivables "
        "collection period 45 days; payables payment period 30 days. The length of "
        "the cash operating cycle is:"))
    B.append(U("A. 45 days"))
    B.append(U("B. 75 days"))
    B.append(U("C. 105 days"))
    B.append(U("D. 135 days"))

    # ---- Q8
    B.append(H3("Question 8 (2 marks)"))
    B.append(P(
        "A project has an NPV of $80,000. The present value of the project's sales "
        "revenue is $640,000. Calculated using sensitivity analysis, the percentage "
        "change in selling price that would make the project's NPV zero (other "
        "variables held constant) is closest to:"))
    B.append(U("A. 8.00%"))
    B.append(U("B. 10.00%"))
    B.append(U("C. 12.50%"))
    B.append(U("D. 18.75%"))

    # ---- Q9
    B.append(H3("Question 9 (2 marks)"))
    B.append(P(
        "T Co is appraising a project in a new line of business. A listed proxy "
        "company in the same sector has an equity beta of 1.40 and a market value "
        "debt-to-equity ratio of 0.5:1. Both companies pay tax at 25%. Using the "
        "asset beta approach, the proxy company's asset beta is closest to:"))
    B.append(U("A. 0.93"))
    B.append(U("B. 1.02"))
    B.append(U("C. 1.12"))
    B.append(U("D. 1.40"))

    # ---- Q10
    B.append(H3("Question 10 (2 marks)"))
    B.append(P("Which of the following is the MOST appropriate description of Murabaha financing in Islamic finance?"))
    B.append(U("A. A profit-and-loss sharing partnership in which both parties contribute capital"))
    B.append(U("B. A cost-plus financing arrangement in which the bank purchases an asset and resells it to the client at an agreed mark-up payable in instalments"))
    B.append(U("C. A leasing arrangement in which the bank retains legal ownership and the client has use of the asset for an agreed rental"))
    B.append(U("D. An interest-bearing loan structured to comply with Shariah by relabelling the interest as a fee"))

    # ---- Q11
    B.append(H3("Question 11 (2 marks)"))
    B.append(P(
        "U Co's ordinary shares have just paid a dividend of $0.20. Dividends are "
        "expected to grow at a constant rate of 5% per annum in perpetuity. The "
        "shareholders' required rate of return is 12%. Using the dividend valuation "
        "model with growth, the theoretical ex-dividend share price of U Co is:"))
    B.append(U("A. $1.67"))
    B.append(U("B. $2.86"))
    B.append(U("C. $3.00"))
    B.append(U("D. $4.20"))

    # ---- Q12
    B.append(H3("Question 12 (2 marks)"))
    B.append(P(
        "V Co (a UK-based company) is due to pay a US supplier $1,000,000 in three "
        "months. To set up a money market hedge for this payment, the company must:"))
    B.append(U("A. Borrow GBP today, convert to $ at spot, deposit $ and use the deposit to settle the supplier"))
    B.append(U("B. Deposit GBP today, convert to $ at spot, borrow $ and repay the loan in three months"))
    B.append(U("C. Borrow $ today, convert to GBP at spot, deposit GBP and use the GBP deposit to buy $ at the forward rate"))
    B.append(U("D. Deposit $ today, convert to GBP at spot, borrow GBP and use the GBP loan to repay the deposit"))

    # ---- Q13
    B.append(H3("Question 13 (2 marks)"))
    B.append(P(
        "The money cost of capital of W Co is 12%. The general rate of inflation "
        "is 4% per annum. Using the Fisher equation, the real cost of capital of "
        "W Co is closest to:"))
    B.append(U("A. 7.69%"))
    B.append(U("B. 8.00%"))
    B.append(U("C. 8.33%"))
    B.append(U("D. 16.48%"))

    # ---- Q14
    B.append(H3("Question 14 (2 marks)"))
    B.append(P(
        "X Co orders a single raw material with annual demand of 10,000 units. "
        "Each order costs $40 to place. Holding cost is $5 per unit per annum. "
        "Assuming the basic Economic Order Quantity (EOQ) model applies, the "
        "optimum order quantity is:"))
    B.append(U("A. 200 units"))
    B.append(U("B. 400 units"))
    B.append(U("C. 800 units"))
    B.append(U("D. 1,600 units"))

    # ---- Q15
    B.append(H3("Question 15 (2 marks)"))
    B.append(P(
        "Y Co is operating in a single-period capital rationing situation. All "
        "available projects are divisible and independent, and have positive NPVs. "
        "Which of the following is the MOST appropriate ranking criterion?"))
    B.append(U("A. Highest absolute NPV"))
    B.append(U("B. Highest internal rate of return (IRR)"))
    B.append(U("C. Highest profitability index (NPV per $1 of scarce capital invested)"))
    B.append(U("D. Shortest discounted payback period"))

    B.append(PB())

    # =================================================================
    # SECTION B
    # =================================================================
    B.append(H1("Section B - Case-Based Objective Test Questions"))
    B.append(S("All three scenarios are compulsory. Each scenario is followed by 5 OT questions worth 2 marks each."))

    # ---- Case 1
    B.append(H2("Case 1 - Benvolo Co (10 marks)"))
    B.append(P(
        "Benvolo Co is a manufacturing company evaluating Project Alpha, a four-year "
        "project. The directors have collected the following information:"))
    B.append(U("Initial cost of plant: $2,400,000, payable at the start of year 1 (i.e. at time 0)."))
    B.append(U("Project life: 4 years; estimated scrap value at the end of year 4: $200,000."))
    B.append(U("Tax-allowable depreciation (TAD): 25% reducing balance, with a balancing allowance/charge in the final year."))
    B.append(U("Sales volume: 100,000 units per annum, constant in real terms."))
    B.append(U("Selling price (current prices): $20.00 per unit, inflating at 5% per annum."))
    B.append(U("Variable cost (current prices): $11.00 per unit, inflating at 7% per annum."))
    B.append(U("Fixed costs (current prices): $400,000 per annum, inflating at 5% per annum."))
    B.append(U("Working capital: 10% of the following year's nominal sales revenue, invested in advance and released in full at the end of year 4."))
    B.append(U("Corporation tax: 30%, payable one year in arrears."))
    B.append(U("Nominal cost of capital: 12%."))

    B.append(H3("Question 16 (2 marks)"))
    B.append(P("The tax-allowable depreciation in year 1 is:"))
    B.append(U("A. $400,000     B. $500,000     C. $600,000     D. $800,000"))

    B.append(H3("Question 17 (2 marks)"))
    B.append(P("The selling price per unit in year 2 (in nominal terms) is closest to:"))
    B.append(U("A. $21.00     B. $22.05     C. $22.50     D. $23.15"))

    B.append(H3("Question 18 (2 marks)"))
    B.append(P("The working capital required at time 0 (start of year 1) is:"))
    B.append(U("A. $200,000     B. $210,000     C. $220,500     D. $231,525"))

    B.append(H3("Question 19 (2 marks)"))
    B.append(P("The corporation tax payable on year 4 trading profits will be paid in:"))
    B.append(U("A. Year 3     B. Year 4     C. Year 5     D. Half in year 4 and half in year 5"))

    B.append(H3("Question 20 (2 marks)"))
    B.append(P("Which ONE of the following is NOT a relevant cash flow when computing the NPV of Project Alpha?"))
    B.append(U("A. An apportionment of existing head-office overheads"))
    B.append(U("B. The increase in working capital required at the end of year 1"))
    B.append(U("C. The tax saving generated by the year 1 tax-allowable depreciation"))
    B.append(U("D. The plant scrap value at the end of year 4"))

    B.append(PB())

    # ---- Case 2
    B.append(H2("Case 2 - Kardolia Co (10 marks)"))
    B.append(P(
        "Kardolia Co is a listed consumer goods company. Extracts from its current "
        "financial position are set out below."))
    B.append(U("Annual credit sales: $36 million, generated evenly throughout the year."))
    B.append(U("Average inventory holding period: 50 days."))
    B.append(U("Receivables collection period: 60 days."))
    B.append(U("Payables payment period: 40 days."))
    B.append(U("Capital structure (book values): 5 million ordinary shares of $1 each, reserves of $20 million, and 8% irredeemable loan notes of $10 million nominal."))
    B.append(U("Current ordinary share price: $4.80 cum-dividend; the dividend just announced is $0.20 per share."))
    B.append(U("Equity beta: 1.20."))
    B.append(U("Risk-free rate: 4%; Market risk premium: 6%."))
    B.append(U("Loan notes are trading at $95 ex-interest per $100 nominal."))
    B.append(U("Corporation tax rate: 25%."))
    B.append(U("Assume a 360-day year."))

    B.append(H3("Question 21 (2 marks)"))
    B.append(P("Kardolia Co's cash operating cycle is:"))
    B.append(U("A. 50 days     B. 70 days     C. 110 days     D. 150 days"))

    B.append(H3("Question 22 (2 marks)"))
    B.append(P("The cost of equity of Kardolia Co using the Capital Asset Pricing Model (CAPM) is:"))
    B.append(U("A. 7.20%     B. 10.00%     C. 11.20%     D. 12.40%"))

    B.append(H3("Question 23 (2 marks)"))
    B.append(P("The market value of Kardolia Co's ordinary shares (ex-dividend) is closest to:"))
    B.append(U("A. $5.0m     B. $20.0m     C. $23.0m     D. $24.0m"))

    B.append(H3("Question 24 (2 marks)"))
    B.append(P("The post-tax cost of the irredeemable loan notes is closest to:"))
    B.append(U("A. 5.05%     B. 6.32%     C. 8.00%     D. 8.42%"))

    B.append(H3("Question 25 (2 marks)"))
    B.append(P("Using market values, the weighted average cost of capital (WACC) of Kardolia Co is closest to:"))
    B.append(U("A. 8.05%     B. 8.85%     C. 9.78%     D. 10.32%"))

    B.append(PB())

    # ---- Case 3
    B.append(H2("Case 3 - Zarasol Co (10 marks)"))
    B.append(P(
        "Zarasol Co is a UK-based listed manufacturer with significant overseas trade. "
        "It is due to receive $5,000,000 from a US customer in three months. The "
        "treasurer is reviewing hedging alternatives. Separately, the directors are "
        "considering acquiring Talenza Co, an unlisted company in the same sector."))

    B.append(H3("Foreign Exchange Information"))
    B.append(U("Spot rate: $1.2500 - 1.2520 per GBP1."))
    B.append(U("3-month forward rate: $1.2480 - 1.2510 per GBP1."))
    B.append(U("3-month US$ interest rates: deposit 1.0% pa, borrow 2.0% pa."))
    B.append(U("3-month GBP interest rates: deposit 4.0% pa, borrow 5.0% pa."))
    B.append(U("3-month traded currency option on $: strike rate $1.2500/GBP, premium $0.020 per GBP1 of cover."))

    B.append(H3("Acquisition Information"))
    B.append(U("Talenza Co's after-tax earnings: $1.2 million per annum, sustainable."))
    B.append(U("Average price-earnings (P/E) ratio of listed comparable companies: 14."))
    B.append(U("Conventional adjustment factor for unquoted status / illiquidity: 0.7."))

    B.append(H3("Question 26 (2 marks)"))
    B.append(P("Using a forward exchange contract, the GBP receipt in 3 months from converting the $5,000,000 receipt is closest to:"))
    B.append(U("A. GBP 3,989,617"))
    B.append(U("B. GBP 3,996,803"))
    B.append(U("C. GBP 4,006,411"))
    B.append(U("D. GBP 4,012,847"))

    B.append(H3("Question 27 (2 marks)"))
    B.append(P("Using a money market hedge, the GBP receipt in 3 months is closest to:"))
    B.append(U("A. GBP 3,973,742"))
    B.append(U("B. GBP 4,013,479"))
    B.append(U("C. GBP 4,030,116"))
    B.append(U("D. GBP 4,055,388"))

    B.append(H3("Question 28 (2 marks)"))
    B.append(P("To use a currency option to hedge the future $ receipt, Zarasol Co should:"))
    B.append(U("A. Buy a put option on US dollars"))
    B.append(U("B. Buy a call option on US dollars"))
    B.append(U("C. Sell a put option on GBP"))
    B.append(U("D. Sell a call option on US dollars"))

    B.append(H3("Question 29 (2 marks)"))
    B.append(P("Using the price-earnings (P/E) valuation method (with the illiquidity adjustment), the value of Talenza Co's equity is:"))
    B.append(U("A. $8.40 million     B. $9.80 million     C. $11.76 million     D. $16.80 million"))

    B.append(H3("Question 30 (2 marks)"))
    B.append(P("Which of the following is a significant LIMITATION of using the P/E valuation method to value Talenza Co?"))
    B.append(U("A. Listed comparable companies may not have identical risk profiles, growth prospects or accounting policies"))
    B.append(U("B. The method requires the use of a discount rate which is hard to estimate"))
    B.append(U("C. The method is based purely on cash flows and ignores reported earnings"))
    B.append(U("D. The method always produces a valuation higher than the net asset value of the company"))

    B.append(PB())

    # =================================================================
    # SECTION C
    # =================================================================
    B.append(H1("Section C - Constructed Response Questions"))
    B.append(S("Both questions are compulsory. Each carries 20 marks. Show ALL workings clearly. Round monetary amounts to the nearest $000 in tables and show full calculations to two decimal places where required."))
    B.append(BR())

    # ---- Q31 Tenzaro Co
    B.append(H2("Question 31 - Tenzaro Co (20 marks)"))
    B.append(P(
        "Tenzaro Co is a listed manufacturing company evaluating a four-year project, "
        "Project Beta, to launch a new consumer product. The Finance Director has "
        "assembled the following information:"))
    B.append(U("Initial cost of plant: $2,500,000, payable at time 0."))
    B.append(U("Project life: 4 years; estimated scrap value of the plant at the end of year 4: $400,000."))
    B.append(U("Tax-allowable depreciation: 25% reducing balance method, with a balancing allowance or charge in the final year."))
    B.append(U("Sales volume in year 1: 50,000 units, growing in real terms by 10% per annum."))
    B.append(U("Selling price (current prices): $35.00 per unit, expected to inflate at 4% per annum."))
    B.append(U("Variable cost (current prices): $14.00 per unit, expected to inflate at 6% per annum."))
    B.append(U("Fixed costs directly attributable to the project (current prices): $300,000 per annum, expected to inflate at 5% per annum."))
    B.append(U("Working capital required: 12% of the following year's nominal sales revenue, invested in advance. Working capital is recovered in full at the end of year 4."))
    B.append(U("Corporation tax: 25%, payable in the same year as the related profits."))
    B.append(U("Tenzaro Co's real cost of capital is 7%; general inflation is forecast at 5% per annum."))
    B.append(U("Tenzaro Co has sufficient profits from existing activities to absorb any tax losses arising on Project Beta in the year in which they occur."))

    B.append(H3("Required:"))
    B.append(P("(a) Calculate the net present value (NPV) of Project Beta and advise the directors of Tenzaro Co whether the project should be undertaken. (15 marks)"))
    B.append(P("(b) Discuss two limitations of using NPV as an investment appraisal technique and explain how sensitivity analysis can be used to address risk and uncertainty. (5 marks)"))

    B.append(BR())
    B.append(S("Note: Round nominal amounts to the nearest $ in workings; you may round to the nearest $000 in your final NPV table."))

    B.append(PB())

    # ---- Q32 Hexano / Polari
    B.append(H2("Question 32 - Hexano Co (20 marks)"))
    B.append(P(
        "Hexano Co is a listed company that is wholly equity financed. The directors "
        "are considering acquiring Polari Co, a smaller listed competitor in the same "
        "industry. The following information has been gathered:"))

    B.append(H3("Hexano Co"))
    B.append(U("10 million ordinary shares in issue; current ex-dividend share price $5.00."))
    B.append(U("Dividend just paid: $0.30 per share; expected dividend growth: 4% per annum."))
    B.append(U("Equity beta: 0.95."))
    B.append(U("Capital structure: 100% equity (no debt)."))

    B.append(H3("Polari Co"))
    B.append(U("5 million ordinary shares in issue; current ex-dividend share price $4.00."))
    B.append(U("Dividend just paid: $0.20 per share; expected dividend growth: 5% per annum."))
    B.append(U("Equity beta: 1.30."))
    B.append(U("6% irredeemable loan notes of $20 million nominal, currently quoted at $90 ex-interest per $100 nominal."))

    B.append(H3("Other Information"))
    B.append(U("Risk-free rate of return: 3%."))
    B.append(U("Equity risk premium (Rm - Rf): 6%."))
    B.append(U("Corporation tax rate: 25%."))
    B.append(U("Following the acquisition, all of Polari Co's debt would be repaid and the combined entity would be financed entirely by equity (i.e., it would maintain Hexano's pre-acquisition capital structure)."))

    B.append(H3("Required:"))
    B.append(P("(a) Calculate the value of Polari Co's equity using the dividend valuation model, applying a cost of equity derived from CAPM. (3 marks)"))
    B.append(P("(b) Calculate the weighted average cost of capital (WACC) of Polari Co BEFORE the acquisition, using market values. (8 marks)"))
    B.append(P("(c) Using the asset beta approach, calculate an appropriate discount rate for the combined entity AFTER the acquisition, given that the combined business will be all-equity financed. (5 marks)"))
    B.append(P("(d) Discuss TWO limitations of using CAPM and WACC when appraising an acquisition target. (4 marks)"))

    B.append(PB())

    # =================================================================
    # FORMULAE SHEET (concise reference)
    # =================================================================
    B.append(H1("Formulae & Tables (Reference)"))
    B.append(S("This is a concise reference to the standard ACCA FM formulae sheet. The full formulae sheet, present-value and annuity tables are provided in the live exam."))

    B.append(H3("Cost of Capital"))
    B.append(P("Cost of equity (CAPM):  E(ri) = Rf + Bi (E(rm) - Rf)"))
    B.append(P("Cost of equity (DGM):  ke = D0(1+g) / P0  +  g"))
    B.append(P("After-tax cost of irredeemable debt:  Kd = i (1 - t) / P0"))
    B.append(P("Cost of redeemable debt:  IRR of post-tax cash flows of the bond"))
    B.append(P("Asset beta:  Ba = Be * [E / (E + D(1 - t))]  +  Bd * [D(1 - t) / (E + D(1 - t))]"))
    B.append(P("Equity beta (regear):  Be = Ba * [1 + D(1 - t)/E]   (assuming Bd = 0)"))
    B.append(P("WACC = (E / (E+D)) * Ke + (D / (E+D)) * Kd(1-t)"))

    B.append(H3("Investment Appraisal"))
    B.append(P("NPV = sum of [CFt / (1 + r)^t]  -  Initial Investment"))
    B.append(P("Annuity factor:  AF(r, n) = [1 - (1+r)^-n] / r"))
    B.append(P("Equivalent Annual Cost (EAC) = PV of total costs / AF(r, n)"))
    B.append(P("Fisher equation:  (1 + money) = (1 + real) * (1 + inflation)"))
    B.append(P("Sensitivity (%) = NPV / PV of variable being flexed"))

    B.append(H3("Working Capital"))
    B.append(P("Cash operating cycle = Inventory days + Receivables days - Payables days"))
    B.append(P("EOQ = sqrt(2 * Co * D / Ch)"))
    B.append(P("Miller-Orr spread = 3 * [(0.75 * Tx cost * variance) / interest rate]^(1/3)"))

    B.append(H3("Foreign Exchange & Interest Rate Risk"))
    B.append(P("Interest Rate Parity:  F0 = S0 * (1 + ic) / (1 + ib)   (c = counter, b = base)"))
    B.append(P("Purchasing Power Parity:  F0 = S0 * (1 + hc) / (1 + hb)"))
    B.append(P("Money market hedge - receipt: borrow FCY, sell at spot, deposit DCY."))
    B.append(P("Money market hedge - payment: deposit FCY, fund by borrowing DCY at spot."))

    B.append(H3("Business Valuation"))
    B.append(P("Asset basis: net asset value (book / replacement / realisable)."))
    B.append(P("Earnings basis: P/E * sustainable earnings (apply illiquidity discount for unquoted)."))
    B.append(P("Dividend basis (Gordon's growth model):  P0 = D0(1 + g) / (ke - g)."))
    B.append(P("Free cash flow basis: discount free cash flows to firm at WACC; deduct value of debt to derive equity value."))

    B.append(BR())
    B.append(H2("End of Question Paper"))
    B.append(S("Hand in your answer booklet to the invigilator. Do not leave the examination hall during the final 15 minutes."))

    return B


# ------------------------------------------------------------------
# ANSWER BOOKLET
# ------------------------------------------------------------------
def build_answer_booklet():
    B = []

    # ---------- Cover ----------
    B.append(H1("ACCA Financial Management (FM)"))
    B.append(H2("Mock Examination - Suggested Answers & Marking Guide"))
    B.append(P(
        "This booklet contains the suggested solutions to the ACCA FM mock paper. "
        "Step-by-step workings, formulae, examiner-style commentary, common "
        "mistakes and shortcut tips have been provided wherever they are likely "
        "to add exam value. Marks are indicative."))
    B.append(S("All monetary figures are stated in the same currency as the question. Use ACCA standard rounding conventions: 2 decimal places for ratios/rates and the nearest dollar/pound for monetary balances."))
    B.append(RULE())

    # ----------- Section A -----------
    B.append(H1("Section A - Suggested Answers (30 marks)"))
    B.append(P("A summary of correct answers is provided below, followed by short justifications for each item."))

    B.append(TBL(rows=[
        ["Q", "Ans", "Q", "Ans", "Q", "Ans"],
        ["1",  "C",  "6",  "C",  "11", "C"],
        ["2",  "A",  "7",  "B",  "12", "A"],
        ["3",  "A",  "8",  "C",  "13", "A"],
        ["4",  "B",  "9",  "B",  "14", "B"],
        ["5",  "D",  "10", "B",  "15", "C"],
    ], widths=[40, 80, 40, 80, 40, 80]))

    B.append(BR())

    # Q1
    B.append(H3("Q1 - Answer C"))
    B.append(P(
        "Not-for-profit organisations do not have shareholders to enrich; their "
        "objective is to deliver services to their target beneficiaries economically, "
        "efficiently and effectively (the 'three E's' of value for money). Maximising "
        "donations or surpluses is a means, not the end."))
    B.append(S("Examiner tip: NFP questions almost always test the 'value for money' / 3Es concept. Memorise it."))

    # Q2
    B.append(H3("Q2 - Answer A"))
    B.append(P("Kd (post-tax) = i (1 - t) / P0 = 8 (1 - 0.25) / 103 = 6 / 103 = 5.83%."))
    B.append(S("Common trap: forgetting to apply (1 - t), which gives 7.77% (option C); or using nominal value $100, which gives 6.00% (close to option B)."))

    # Q3
    B.append(H3("Q3 - Answer A"))
    B.append(P("Statements (1) and (2) are correct. Under semi-strong EMH, all public information is reflected in prices, so fundamental analysis on public data does not yield consistent abnormal returns. Strong form additionally incorporates insider information."))
    B.append(P("Statement (3) is incorrect: in a weak form market, price patterns are already reflected and technical analysis based purely on past prices does NOT consistently outperform. Statement (4) is incorrect: empirical evidence does NOT support strong form efficiency in real markets."))

    # Q4
    B.append(H3("Q4 - Answer B"))
    B.append(P("JIT seeks to MINIMISE inventory, including safety stock. Higher safety stock contradicts the philosophy of JIT and is therefore not a feature."))

    # Q5
    B.append(H3("Q5 - Answer D"))
    B.append(P("The dollar is at a discount, meaning the dollar will weaken forward. More dollars are needed to buy GBP1 forward, so the rate becomes higher: 1.2500 + 0.0150 = $1.2650/GBP1."))
    B.append(S("Trap: many candidates instinctively subtract $0.0150 to get 1.2350 (option A). Always reason in terms of which currency strengthens / weakens."))

    # Q6
    B.append(H3("Q6 - Answer C"))
    B.append(P("EAC = PV of cost / annuity factor = 30,000 / 3.993 = $7,513."))

    # Q7
    B.append(H3("Q7 - Answer B"))
    B.append(P("Cash operating cycle = inventory days + receivables days - payables days = 60 + 45 - 30 = 75 days."))

    # Q8
    B.append(H3("Q8 - Answer C"))
    B.append(P("Sensitivity (%) = NPV / PV of variable = 80,000 / 640,000 = 12.5%."))
    B.append(S("Common trap: dividing by the project's investment cost or by NPV. Always divide by the PRESENT VALUE of the variable being flexed."))

    # Q9
    B.append(H3("Q9 - Answer B"))
    B.append(P("Asset beta (assuming debt beta is zero) = Be x [E / (E + D(1 - t))] = 1.40 x [1 / (1 + 0.5 x 0.75)] = 1.40 / 1.375 = 1.018, i.e., 1.02."))

    # Q10
    B.append(H3("Q10 - Answer B"))
    B.append(P("Murabaha is a cost-plus financing arrangement: the bank purchases an asset and resells it to the client at a pre-agreed mark-up payable in instalments. Option A describes Musharaka; option C describes Ijara; option D is not Shariah compliant."))

    # Q11
    B.append(H3("Q11 - Answer C"))
    B.append(P("P0 = D0(1 + g) / (ke - g) = 0.20 x 1.05 / (0.12 - 0.05) = 0.21 / 0.07 = $3.00."))

    # Q12
    B.append(H3("Q12 - Answer A"))
    B.append(P("To hedge a future $ payment using the money market: borrow GBP today, convert to $ at the spot rate, place the $ on deposit so that with interest it equals $1m, then use the deposit to settle the supplier in 3 months."))

    # Q13
    B.append(H3("Q13 - Answer A"))
    B.append(P("Fisher equation: (1 + real) = (1 + money) / (1 + inflation) = 1.12 / 1.04 = 1.0769. Real cost = 7.69%."))
    B.append(S("Trap option B (8%) is the simple subtraction; ACCA always wants the multiplicative Fisher form."))

    # Q14
    B.append(H3("Q14 - Answer B"))
    B.append(P("EOQ = sqrt(2 x Co x D / Ch) = sqrt(2 x 40 x 10,000 / 5) = sqrt(160,000) = 400 units."))

    # Q15
    B.append(H3("Q15 - Answer C"))
    B.append(P("Under single-period capital rationing with divisible projects, ranking by profitability index (NPV per $1 of scarce capital) maximises total NPV. Highest absolute NPV ignores the capital constraint; IRR ignores scale; payback is not aligned with shareholder wealth."))

    B.append(PB())

    # ----------- Section B -----------
    B.append(H1("Section B - Suggested Answers (30 marks)"))

    # ---- Case 1
    B.append(H2("Case 1 - Benvolo Co"))

    B.append(TBL(rows=[
        ["Q", "Ans", "Justification"],
        ["16", "C", "TAD year 1 = 2,400,000 x 25% = $600,000."],
        ["17", "B", "20 x 1.05^2 = 20 x 1.1025 = $22.05 per unit."],
        ["18", "B", "WC at T0 = 10% x year-1 nominal sales = 10% x 100,000 x 20 x 1.05 = $210,000."],
        ["19", "C", "Tax is one year in arrears, so year 4 trading profits give rise to tax paid in year 5."],
        ["20", "A", "Apportioned head-office overheads are NOT incremental and are therefore not relevant. (B), (C) and (D) are all incremental cash flows."],
    ], widths=[35, 40, 408]))

    B.append(H3("Q16 - working"))
    B.append(P("Year 1 TAD on plant of $2,400,000 at 25% reducing balance = $600,000. Closing WDV at end of year 1 = $1,800,000."))

    B.append(H3("Q17 - working"))
    B.append(P(
        "Year-1 nominal price = $20 x 1.05 = $21.00 per unit. "
        "Year-2 nominal price = $20 x 1.05^2 = $22.05 per unit."))

    B.append(H3("Q18 - working"))
    B.append(P(
        "Working capital is 10% of NEXT year's nominal sales and is invested in "
        "advance. Therefore at time 0, WC required = 10% x year-1 sales nominal "
        "= 10% x (100,000 units x $20 x 1.05) = 10% x $2,100,000 = $210,000."))

    B.append(H3("Q19 - examiner note"))
    B.append(P(
        "Year 4 profits are taxed one year later, i.e. in year 5. Many candidates "
        "incorrectly select B because tax is mentally associated with the year of "
        "the related profit; ACCA tests the timing convention of one-year-arrears "
        "deliberately."))

    B.append(H3("Q20 - examiner note"))
    B.append(P(
        "Apportionments of fixed head-office costs are NOT incremental cash flows "
        "and must be excluded from project NPV. WC investment, TAD-related tax "
        "savings and scrap value are all relevant."))

    B.append(PB())

    # ---- Case 2
    B.append(H2("Case 2 - Kardolia Co"))

    B.append(TBL(rows=[
        ["Q", "Ans", "Justification"],
        ["21", "B", "Cash op cycle = 50 + 60 - 40 = 70 days."],
        ["22", "C", "Ke = 4% + 1.20 x 6% = 11.20%."],
        ["23", "C", "Ex-div price = 4.80 - 0.20 = $4.60. MV equity = 5m x $4.60 = $23m."],
        ["24", "B", "Kd post-tax = 8 (1 - 0.25) / 95 = 6 / 95 = 6.32%."],
        ["25", "C", "WACC = (23/32.5) x 11.20% + (9.5/32.5) x 6.32% = 7.93% + 1.85% = 9.78%."],
    ], widths=[35, 40, 408]))

    B.append(H3("Detailed working - Q25 (WACC)"))
    B.append(P("MV of equity = 5,000,000 shares x $4.60 = $23,000,000."))
    B.append(P("MV of debt = $10,000,000 nominal x 95/100 = $9,500,000."))
    B.append(P("Total MV = $32,500,000."))
    B.append(P("WACC = (23 / 32.5) x 11.20% + (9.5 / 32.5) x 6.32%"))
    B.append(P("       = 0.7077 x 11.20% + 0.2923 x 6.32%"))
    B.append(P("       = 7.93% + 1.85% = 9.78%."))
    B.append(S("Examiner tip: ALWAYS use market values, not book values, for WACC. Subtract the just-paid dividend to obtain the ex-div equity price."))

    B.append(PB())

    # ---- Case 3
    B.append(H2("Case 3 - Zarasol Co"))

    B.append(TBL(rows=[
        ["Q", "Ans", "Justification"],
        ["26", "B", "Bank sells GBP / buys $ at the higher quote: 5,000,000 / 1.2510 = GBP 3,996,803."],
        ["27", "B", "Money market hedge: borrow $4,975,124 today, convert at 1.2520, deposit GBP 3,973,742 at 1% over 3 months -> GBP 4,013,479."],
        ["28", "A", "Receipt of $ - need right to SELL $ at fixed rate -> buy a put on US dollars."],
        ["29", "C", "Equity value = 1.2m x (14 x 0.7) = 1.2m x 9.8 = $11.76m."],
        ["30", "A", "P/E weakness: comparables may not have identical risk / growth / accounting policies."],
    ], widths=[35, 40, 408]))

    B.append(H3("Detailed working - Q26 (Forward contract)"))
    B.append(P("Quote: $1.2480 - 1.2510 / GBP1. The bank quotes the bid (1.2480) for buying GBP and the ask (1.2510) for selling GBP. Zarasol receives $ and wants to BUY GBP, so the bank SELLS GBP at the ASK (higher) rate of 1.2510."))
    B.append(P("GBP receipt = $5,000,000 / 1.2510 = GBP 3,996,802.56, i.e., GBP 3,996,803."))

    B.append(H3("Detailed working - Q27 (Money market hedge)"))
    B.append(P(
        "Step 1 - Borrow $ today: $ borrowing rate is 2% pa = 0.5% over 3 months. "
        "Borrow $5,000,000 / 1.005 = $4,975,124."))
    B.append(P(
        "Step 2 - Convert $ to GBP at spot: Zarasol BUYS GBP, the bank SELLS GBP "
        "at the ASK spot of 1.2520. GBP raised today = $4,975,124 / 1.2520 = "
        "GBP 3,973,742."))
    B.append(P(
        "Step 3 - Deposit GBP for 3 months at 4% pa = 1% for 3 months: "
        "GBP receipt in 3 months = 3,973,742 x 1.01 = GBP 4,013,479."))
    B.append(P(
        "Step 4 - In 3 months: receive $5,000,000 from the customer and use it to "
        "repay the $ loan plus interest, i.e. $4,975,124 x 1.005 = $5,000,000. "
        "GBP deposit settles the hedge."))
    B.append(S("Comparison: forward GBP 3,996,803 vs money market GBP 4,013,479 -> the money market hedge gives Zarasol more GBP and is therefore preferred (assuming credit lines are available)."))

    B.append(H3("Detailed working - Q28 (Option direction)"))
    B.append(P(
        "Zarasol will receive $ and will sell those $ to buy GBP. To hedge the risk "
        "that the $ weakens (i.e., $/GBP rate rises), Zarasol needs the right but "
        "not the obligation to SELL $ at a known rate. This is a PUT option on US "
        "dollars (equivalently, a call option on GBP). If $ strengthens, Zarasol "
        "lets the option lapse and converts at the better spot rate."))

    B.append(H3("Detailed working - Q29 (P/E valuation)"))
    B.append(P("Adjusted P/E = 14 x 0.7 = 9.8."))
    B.append(P("Equity value = sustainable earnings x adjusted P/E = $1.2m x 9.8 = $11.76m."))

    B.append(H3("Detailed working - Q30"))
    B.append(P(
        "Key P/E weaknesses include: (i) listed comparables may differ from the "
        "target in risk, growth, capital structure or accounting policies; "
        "(ii) the use of historical earnings, which may not be sustainable; "
        "(iii) the choice of an illiquidity / unquoted-status adjustment is "
        "subjective. Option A captures the most fundamental of these."))

    B.append(PB())

    # ----------- Section C - Q31 -----------
    B.append(H1("Section C - Suggested Solutions (40 marks)"))

    B.append(H2("Question 31 - Tenzaro Co (20 marks)"))
    B.append(H3("(a) NPV of Project Beta (15 marks)"))

    B.append(P("Step 1 - Determine the nominal cost of capital using the Fisher equation:"))
    B.append(P("(1 + money) = (1 + 0.07) x (1 + 0.05) = 1.1235  ->  Money cost of capital = 12.35% per annum."))

    B.append(P("Step 2 - Inflate sales volumes, prices, variable costs and fixed costs."))

    B.append(H3("Working W1 - Nominal sales revenue ($)"))
    B.append(TBL(rows=[
        ["Year", "Volume (units)", "SP per unit ($)", "Sales revenue ($)"],
        ["1", "50,000",  "35.00 x 1.04   = 36.40", "1,820,000"],
        ["2", "55,000",  "35.00 x 1.04^2 = 37.856", "2,082,080"],
        ["3", "60,500",  "35.00 x 1.04^3 = 39.370", "2,381,815"],
        ["4", "66,550",  "35.00 x 1.04^4 = 40.945", "2,724,617"],
    ], widths=[50, 110, 160, 163]))

    B.append(H3("Working W2 - Nominal variable costs ($)"))
    B.append(TBL(rows=[
        ["Year", "Volume (units)", "VC per unit ($)", "Variable cost ($)"],
        ["1", "50,000",  "14.00 x 1.06   = 14.840", "742,000"],
        ["2", "55,000",  "14.00 x 1.06^2 = 15.730", "865,172"],
        ["3", "60,500",  "14.00 x 1.06^3 = 16.674", "1,008,789"],
        ["4", "66,550",  "14.00 x 1.06^4 = 17.675", "1,176,251"],
    ], widths=[50, 110, 160, 163]))

    B.append(H3("Working W3 - Nominal fixed costs ($)"))
    B.append(TBL(rows=[
        ["Year", "Calc", "Fixed cost ($)"],
        ["1", "300,000 x 1.05",   "315,000"],
        ["2", "300,000 x 1.05^2", "330,750"],
        ["3", "300,000 x 1.05^3", "347,288"],
        ["4", "300,000 x 1.05^4", "364,652"],
    ], widths=[50, 270, 163]))

    B.append(H3("Working W4 - Tax-allowable depreciation (TAD) ($)"))
    B.append(TBL(rows=[
        ["Year", "Calc",                                "TAD",     "WDV c/f"],
        ["1",   "2,500,000 x 25%",                     "625,000", "1,875,000"],
        ["2",   "1,875,000 x 25%",                     "468,750", "1,406,250"],
        ["3",   "1,406,250 x 25%",                     "351,563", "1,054,688"],
        ["4",   "1,054,688 - 400,000 (bal allowance)", "654,688", "0"],
    ], widths=[50, 230, 90, 113]))
    B.append(P("Total TAD over project life = 2,100,000 = 2,500,000 cost - 400,000 scrap (check OK)."))

    B.append(H3("Working W5 - Working capital ($)"))
    B.append(TBL(rows=[
        ["Time", "Required WC = 12% of next year sales", "WC bal", "Incremental cash flow"],
        ["0",   "12% x 1,820,000",  "218,400", "(218,400)"],
        ["1",   "12% x 2,082,080",  "249,850", "(31,450)"],
        ["2",   "12% x 2,381,815",  "285,818", "(35,968)"],
        ["3",   "12% x 2,724,617",  "326,954", "(41,136)"],
        ["4",   "Recovered (project ends)",     "0",       "326,954"],
    ], widths=[40, 200, 80, 163]))

    B.append(PB())

    B.append(H3("Step 3 - NPV computation ($000s)"))
    B.append(TBL(rows=[
        ["$000",                "T0",      "T1",     "T2",     "T3",     "T4"],
        ["Sales (W1)",          "",        "1,820",  "2,082",  "2,382",  "2,725"],
        ["Variable cost (W2)",  "",        "(742)",  "(865)",  "(1,009)","(1,176)"],
        ["Contribution",        "",        "1,078",  "1,217",  "1,373",  "1,549"],
        ["Fixed cost (W3)",     "",        "(315)",  "(331)",  "(347)",  "(365)"],
        ["TAD (W4)",            "",        "(625)",  "(469)",  "(352)",  "(655)"],
        ["Taxable profit",      "",        "138",    "417",    "674",    "529"],
        ["Tax @ 25%",           "",        "(35)",   "(104)",  "(168)",  "(132)"],
        ["Profit after tax",    "",        "103",    "313",    "506",    "397"],
        ["Add back TAD",        "",        "625",    "469",    "352",    "655"],
        ["Operating cash flow", "",        "728",    "782",    "858",    "1,052"],
        ["Plant cost / scrap",  "(2,500)", "",       "",       "",       "400"],
        ["Working capital (W5)","(218)",   "(31)",   "(36)",   "(41)",   "327"],
        ["Net cash flow",       "(2,718)", "697",    "746",    "817",    "1,779"],
        ["DF @ 12.35%",         "1.000",   "0.890",  "0.792",  "0.705",  "0.628"],
        ["Present value",       "(2,718)", "620",    "591",    "576",    "1,117"],
    ], widths=[133, 70, 70, 70, 70, 70]))

    B.append(P("NPV = -2,718 + 620 + 591 + 576 + 1,117 = +$186,000 (approximately, due to rounding to $000)."))
    B.append(P("More precisely, using unrounded figures: NPV = +$184,490."))

    B.append(H3("Conclusion"))
    B.append(P("The NPV of Project Beta is positive (approximately +$184,000). On the basis of this financial appraisal, the project is acceptable as it is expected to add to shareholder wealth. The directors should also consider sensitivity to key variables (see (b)), strategic fit and any non-financial factors before making the final decision."))
    B.append(S("Marking guide (a): nominal cost of capital - 1; nominal sales/VC/FC tables - 4; TAD - 2; tax - 1; working capital - 2; NPV table and discounting - 4; conclusion - 1. Total 15."))

    B.append(H3("(b) Limitations of NPV and the role of sensitivity analysis (5 marks)"))
    B.append(P(
        "NPV is widely regarded as the technically superior investment appraisal "
        "method because it discounts all relevant cash flows at the firm's cost of "
        "capital. However, it has practical limitations, including:"))
    B.append(U("Reliance on forecasts. Cash flow estimates over a multi-year horizon are inherently uncertain, particularly for sales volumes, prices and inflation rates. Errors compound over time."))
    B.append(U("Single discount rate assumption. NPV applies a constant discount rate, but project risk and the cost of finance can change over the project life or differ from the firm's average risk."))
    B.append(U("Difficulty incorporating strategic value. Real options (such as the option to delay, expand or abandon) are not captured by a single-point NPV."))
    B.append(P(
        "Sensitivity analysis tackles the first limitation by quantifying how much "
        "each variable can deteriorate before NPV becomes zero. The percentage "
        "change is computed as: Sensitivity (%) = NPV / PV of variable. Variables "
        "with the smallest sensitivity (i.e., lowest tolerance) are the highest "
        "risk and should be subject to additional scrutiny, hedging or scenario "
        "analysis. Sensitivity analysis is a useful one-variable-at-a-time risk "
        "tool but does not capture interdependencies; for that, simulation "
        "(Monte Carlo) or scenario analysis is needed."))
    B.append(S("Marking guide (b): up to 1 mark per limitation (max 2); up to 3 marks for explanation of sensitivity analysis with formula and interpretation."))

    B.append(PB())

    # ----------- Section C - Q32 -----------
    B.append(H2("Question 32 - Hexano Co (20 marks)"))

    B.append(H3("(a) Value of Polari Co's equity using DVM (3 marks)"))
    B.append(P("Cost of equity (CAPM): Ke = 3% + 1.30 x 6% = 3% + 7.8% = 10.80%."))
    B.append(P("Dividend valuation model with growth: P0 = D0(1 + g) / (Ke - g) = 0.20 x 1.05 / (0.108 - 0.05) = 0.21 / 0.058 = $3.62 per share."))
    B.append(P("Equity value = 5,000,000 shares x $3.62 = $18.10 million."))
    B.append(S("Marking: CAPM 1, DVM formula and value 1, total equity value 1."))

    B.append(H3("(b) WACC of Polari Co before acquisition (8 marks)"))

    B.append(P("Step 1 - Cost of equity using CAPM (from (a)): Ke = 10.80%."))

    B.append(P("Step 2 - Post-tax cost of irredeemable debt:"))
    B.append(P("Kd = i (1 - t) / P0 = 6 (1 - 0.25) / 90 = 4.5 / 90 = 5.00%."))

    B.append(P("Step 3 - Market values:"))
    B.append(P("MV equity (using current ex-dividend share price as required by ACCA convention):"))
    B.append(P("MV(E) = 5,000,000 shares x $4.00 = $20.00 million."))
    B.append(P("MV(D) = $20m nominal x 90 / 100 = $18.00 million."))
    B.append(P("Total MV = $38.00 million."))

    B.append(P("Step 4 - WACC:"))
    B.append(P("WACC = (E / V) x Ke + (D / V) x Kd(1 - t)"))
    B.append(P("       = (20 / 38) x 10.80% + (18 / 38) x 5.00%"))
    B.append(P("       = 0.5263 x 10.80% + 0.4737 x 5.00%"))
    B.append(P("       = 5.68% + 2.37% = 8.05%."))

    B.append(S("Marking: CAPM Ke 1, Kd post-tax 2, MV equity 1, MV debt 1, weights 1, WACC 2."))
    B.append(S("Examiner tip: candidates often use the DVM equity value computed in (a) as MV(E) when calculating WACC. Use the OBSERVED market price ($4.00) wherever the company is listed - the DVM value is a theoretical valuation, not the market value."))

    B.append(H3("(c) Discount rate for the combined entity (5 marks)"))

    B.append(P("Step 1 - Asset (ungeared) beta of Polari Co:"))
    B.append(P("Ba(Polari) = Be x [E / (E + D(1 - t))]"))
    B.append(P("           = 1.30 x [20 / (20 + 18 x 0.75)]"))
    B.append(P("           = 1.30 x [20 / 33.5]"))
    B.append(P("           = 1.30 x 0.5970 = 0.776."))

    B.append(P("Step 2 - Asset beta of Hexano Co (already all-equity):"))
    B.append(P("Ba(Hexano) = Be(Hexano) = 0.95."))

    B.append(P("Step 3 - Combined asset beta (weighted by market value of total firm):"))
    B.append(P("Total firm value of Hexano = $50m equity (10m x $5.00)."))
    B.append(P("Total firm value of Polari = $20m equity + $18m debt = $38m."))
    B.append(P("Combined asset beta = (50 / 88) x 0.95 + (38 / 88) x 0.776"))
    B.append(P("                    = 0.5682 x 0.95 + 0.4318 x 0.776"))
    B.append(P("                    = 0.540 + 0.335 = 0.875."))

    B.append(P("Step 4 - Combined cost of equity (since the combined entity is all-equity, equity beta equals asset beta):"))
    B.append(P("Ke(combined) = Rf + Ba x (Rm - Rf) = 3% + 0.875 x 6% = 3% + 5.25% = 8.25%."))
    B.append(P("As the combined entity has no debt, WACC(combined) = Ke(combined) = 8.25%."))

    B.append(S("Marking: ungear Polari beta 2, weighting using total firm values 1, Hexano beta 0.5, regear & CAPM 1.5."))
    B.append(S("Examiner tip: weight asset betas using TOTAL FIRM values (E + D at MV), NOT equity values, because asset beta reflects the risk of the assets/operations as a whole."))

    B.append(H3("(d) Limitations of CAPM/WACC for acquisition appraisal (4 marks)"))
    B.append(U("CAPM rests on simplifying assumptions (single-period horizon, frictionless markets, all investors hold the market portfolio, ability to borrow/lend at the risk-free rate). These do not hold in practice and the model may understate the true required return on a target with idiosyncratic risk."))
    B.append(U("Beta estimation problems. Historical betas are noisy and may not reflect future risk; thinly traded stocks have unreliable betas. For private targets, proxy betas must be used and may not be a good match."))
    B.append(U("WACC assumes constant capital structure and constant business risk. After an acquisition, gearing, business risk and integration costs can change materially, so the existing WACC is no longer appropriate."))
    B.append(U("WACC ignores synergy value, integration risk and changes in growth profile - all critical drivers of acquisition value. A discount rate alone cannot capture them."))
    B.append(S("Marking: 2 marks per well-developed limitation, max 4."))

    B.append(PB())

    # ---------- Closing pages ----------
    B.append(H1("Marking Summary & Examiner's General Comments"))

    B.append(H3("Mark Distribution"))
    B.append(TBL(rows=[
        ["Section", "Marks", "Source of Marks"],
        ["A (Q1-Q15)",  "30", "1 mark each for correct answer x 15, 1 mark each for justification quality (in graded marking)."],
        ["B (Q16-Q30)", "30", "Across Cases 1, 2 and 3 - each case 10 marks."],
        ["Q31",         "20", "(a) NPV table 15; (b) discussion 5."],
        ["Q32",         "20", "(a) DVM 3; (b) WACC 8; (c) Combined rate 5; (d) Discussion 4."],
        ["TOTAL",       "100", ""],
    ], widths=[80, 60, 343]))

    B.append(H3("Examiner's General Tips"))
    B.append(U("Read all data once. Identify Section C requirements first - allocating 36 minutes to each ensures you bank the easier marks (DVM, CAPM, EOQ, ratios) before tackling NPV tables."))
    B.append(U("Always show workings in tables - this protects calculation marks even when the final number is wrong (own-figure rule)."))
    B.append(U("State the FORMULA before plugging numbers in. Examiners reward correctly stated formulae even with arithmetic slips."))
    B.append(U("Use ex-dividend share prices and market values for WACC; use one-year-arrears tax timing only when explicitly stated."))
    B.append(U("In discussion parts, structure: state the point, develop it, then link it back to the scenario."))
    B.append(U("Time is the single biggest constraint - do NOT spend more than 36 minutes on each Section C question, even if your NPV table is unfinished. Move on, return at the end."))

    B.append(H3("Common Mistakes Reflected in this Mock"))
    B.append(U("Forgetting to apply (1 - t) to the cost of debt (Q2)."))
    B.append(U("Adding/subtracting the wrong sign on a forward FX premium/discount (Q5)."))
    B.append(U("Using simple subtraction in the Fisher equation rather than the multiplicative form (Q13)."))
    B.append(U("Using book values instead of market values for WACC (Case 2 and Q32)."))
    B.append(U("Apportioned head-office overheads being treated as a relevant cash flow (Q20)."))
    B.append(U("Using DVM equity value as the WACC weight rather than the observed market price (Q32(b))."))
    B.append(U("Weighting combined asset beta by equity value rather than total firm value (Q32(c))."))

    B.append(BR())
    B.append(H2("End of Suggested Answers"))
    B.append(S("This mock paper and answer booklet were generated locally for revision purposes. Always cross-check your final preparation against the most recent ACCA Specimen Exam, ACCA Examiner's Report and the official ACCA FM syllabus."))

    return B


# ------------------------------------------------------------------
# Main
# ------------------------------------------------------------------
def main():
    # 1) Question Paper
    qp_blocks = build_question_paper()
    qp_builder = PDFBuilder()
    qp_builder.render(qp_blocks)
    qp_builder.add_footers("ACCA FM Mock Examination - Question Paper")
    write_pdf(
        "ACCA_FM_Mock_Question_Paper.pdf",
        qp_builder,
        "ACCA FM Mock - Question Paper",
    )
    print("Wrote: ACCA_FM_Mock_Question_Paper.pdf")

    # 2) Answer Booklet
    ab_blocks = build_answer_booklet()
    ab_builder = PDFBuilder()
    ab_builder.render(ab_blocks)
    ab_builder.add_footers("ACCA FM Mock Examination - Answer Booklet")
    write_pdf(
        "ACCA_FM_Mock_Answer_Booklet.pdf",
        ab_builder,
        "ACCA FM Mock - Answer Booklet",
    )
    print("Wrote: ACCA_FM_Mock_Answer_Booklet.pdf")


if __name__ == "__main__":
    main()
