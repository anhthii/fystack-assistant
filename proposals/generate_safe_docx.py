from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

doc = Document()

style = doc.styles['Normal']
font = style.font
font.name = 'Arial'
font.size = Pt(11)

# --- Helper functions ---
def add_heading_text(text, level=1):
    h = doc.add_heading(text, level=level)
    for run in h.runs:
        run.font.color.rgb = RGBColor(0, 0, 0)
    return h

def add_bold_para(text):
    p = doc.add_paragraph()
    run = p.add_run(text)
    run.bold = True
    return p

def add_para(text):
    return doc.add_paragraph(text)

def add_indented(text, bold_prefix=None):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.5)
    if bold_prefix:
        run = p.add_run(bold_prefix)
        run.bold = True
        p.add_run(text)
    else:
        p.add_run(text)
    return p

# --- Title ---
title = doc.add_heading('SAFE (SIMPLE AGREEMENT FOR FUTURE EQUITY)', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER
for run in title.runs:
    run.font.color.rgb = RGBColor(0, 0, 0)

# --- Parties ---
add_para('THIS SAFE (Simple Agreement for Future Equity) is entered into as of [DATE], by and between:')

add_bold_para('The Company:')
add_para('FYSTACK LABS COMPANY LIMITED\n(Vietnamese Registration No.: 0319201857)\nAddress: Floor 5, Blocks B1–B5, Topaz Elite Commercial Centre, 547–549 Ta Quang Buu, Chanh Hung Ward, Ho Chi Minh City, Vietnam\nRepresented by: Mr. Thi Nguyen Dang Anh ("Founder")')

add_bold_para('The Investors:')
add_para('1. Mr. Rafael Pedrola\n   Email: rafael.pedrola@gmail.com\n   ("Investor 1")')
add_para('2. Mrs. Tran Jade Pedrola\n   Email: tranjade83@gmail.com\n   ("Investor 2")')
add_para('(Investor 1 and Investor 2 collectively referred to as the "Investors")')

# --- Recitals ---
add_heading_text('RECITALS', level=1)
add_para('A. The Company is an operating company incorporated in Vietnam and intends to incorporate a holding company in Singapore (the "Singapore Parent") in Q2 2026.')
add_para('B. The Investors wish to invest in the Company, and the Company wishes to accept such investment, on the terms set forth herein.')
add_para('C. This SAFE shall convert into equity of the Singapore Parent upon the occurrence of a triggering event as defined below.')
add_para('D. The Investors are investing jointly as a married couple, and their combined investment shall be treated as a single investment for the purposes of this SAFE.')

# --- Section 1: Definitions ---
add_heading_text('1. DEFINITIONS', level=1)

definitions = [
    ('"Valuation Cap"', ' means USD $8,000,000 (Eight Million United States Dollars).'),
    ('"Purchase Amount"', ' means the total amount in USDC paid by the Investors to the Company in consideration for this SAFE: USDC 25,000 (In words: Twenty-Five Thousand USDC).'),
    ('"Singapore Parent"', ' means the holding company to be incorporated in Singapore by the Founder, which shall become the parent entity of the Company.'),
    ('"Equity Financing"', ' means a bona fide transaction or series of transactions with the principal purpose of raising capital, pursuant to which the Singapore Parent issues and sells its preferred equity interests (the "Preferred Shares") at a fixed pre-money valuation.'),
    ('"Conversion Shares"', ' means the shares of the Singapore Parent\'s preferred equity issued to the Investors upon conversion of this SAFE.'),
    ('"Dissolution Event"', ' means (i) a voluntary termination of operations, (ii) a general assignment for the benefit of the Company\'s creditors, or (iii) any other liquidation, dissolution, or winding up of the Company and/or the Singapore Parent (excluding a Liquidity Event).'),
    ('"Liquidity Event"', ' means (i) a Change of Control, or (ii) an Initial Public Offering.'),
    ('"Change of Control"', ' means (i) a transaction in which any person or group acquires more than 50% of the outstanding voting shares of the Singapore Parent, or (ii) a sale, lease, exclusive license, or other disposition of all or substantially all of the assets of the Singapore Parent and its subsidiaries.'),
    ('"SAFE Holder Percentage"', ' means the percentage equal to the Purchase Amount divided by the Valuation Cap.'),
]

for bold_term, rest in definitions:
    p = doc.add_paragraph()
    run = p.add_run(bold_term)
    run.bold = True
    p.add_run(rest)

# --- Section 2: Investment ---
add_heading_text('2. INVESTMENT', level=1)

add_para('2.1. In exchange for the Purchase Amount, the Company hereby issues this SAFE to the Investors, which entitles the Investors to Conversion Shares upon the occurrence of a triggering event as described in Section 3.')

p = doc.add_paragraph('2.2. The Investors shall transfer 100% of the Purchase Amount in USDC to the following wallet address ("The Wallet"):')
add_indented('Solana: [wallet address]', bold_prefix='')
add_para('The Purchase Amount shall be denominated and settled exclusively in USDC. For the purposes of this SAFE, 1 USDC shall be deemed equivalent to 1 USD.')

add_para('2.3. The Investors shall complete the transfer before [CLOSING DATE] ("Closing Date").')

add_para('2.4. The investment shall be split between the Investors as follows:')
add_indented('Investor 1 (Rafael Pedrola): [___]%')
add_indented('Investor 2 (Tran Jade Pedrola): [___]%')
add_para('Both Investors shall hold their respective Conversion Shares individually upon conversion.')

# --- Section 3: Conversion Events ---
add_heading_text('3. CONVERSION EVENTS', level=1)

add_heading_text('3.1. Equity Financing (Next Priced Round)', level=2)
add_para('Upon the closing of an Equity Financing by the Singapore Parent:')
add_para('(a) This SAFE shall automatically convert into Conversion Shares at a price per share equal to the lesser of:')
add_indented('(i) the price per share paid by investors in the Equity Financing; or')
add_indented('(ii) the price per share obtained by dividing the Valuation Cap by the fully diluted capitalisation of the Singapore Parent immediately prior to the Equity Financing (the "SAFE Price").')
add_para('(b) The number of Conversion Shares issued shall be equal to the Purchase Amount divided by the applicable conversion price.')
add_para('(c) The Conversion Shares shall carry the same rights, preferences, privileges, and restrictions as the Preferred Shares issued in the Equity Financing.')

add_heading_text('3.2. Liquidity Event', level=2)
add_para('If a Liquidity Event occurs before the conversion of this SAFE, the Investors shall, at their option, either:')
add_indented('(i) receive a payment equal to the Purchase Amount in USDC; or')
add_indented('(ii) convert this SAFE into ordinary shares of the Singapore Parent at a price per share equal to the Valuation Cap divided by the fully diluted capitalisation, and participate in the Liquidity Event on the same terms as other shareholders.')

add_heading_text('3.3. Dissolution Event', level=2)
add_para('If a Dissolution Event occurs before the conversion of this SAFE, the Company shall pay the Investors an amount equal to the Purchase Amount, prior to any distribution to holders of ordinary shares. Payment may be made in USDC or USD equivalent.')

# --- Section 4: Incorporation ---
add_heading_text('4. INCORPORATION OF SINGAPORE PARENT', level=1)
add_para('4.1. The Founder undertakes to incorporate the Singapore Parent no later than 30 September 2026.')
add_para('4.2. Upon incorporation, the Founder shall procure that the Singapore Parent assumes all obligations of the Company under this SAFE by way of a novation or assignment agreement.')
add_para('4.3. The Company and the Founder jointly and severally guarantee all obligations under this SAFE until the Singapore Parent has validly assumed such obligations.')
add_para('4.4. The Singapore Parent shall be structured such that it holds 100% of the equity of the Company (or substantially all operating assets are transferred to the Singapore Parent or its subsidiaries).')

# --- Section 5: Investor Rights ---
add_heading_text('5. INVESTOR RIGHTS', level=1)
p = doc.add_paragraph()
run = p.add_run('5.1. Information Rights.')
run.bold = True
p.add_run(' The Investors shall have the right to receive quarterly financial summaries and annual financial statements of the Company (and the Singapore Parent once incorporated).')

p = doc.add_paragraph()
run = p.add_run('5.2. Pro-Rata Rights.')
run.bold = True
p.add_run(' The Investors shall have the right, but not the obligation, to participate pro-rata in the Equity Financing round into which this SAFE converts, and in subsequent financing rounds, to maintain their percentage ownership.')

p = doc.add_paragraph()
run = p.add_run('5.3. Most Favoured Nation.')
run.bold = True
p.add_run(' If the Company or the Singapore Parent issues any subsequent SAFEs with terms more favourable than this SAFE (including a lower valuation cap), the Investors may elect to adopt such more favourable terms.')

# --- Section 6: Company Warranties ---
add_heading_text('6. COMPANY REPRESENTATIONS AND WARRANTIES', level=1)
add_para('The Company and the Founder represent and warrant that:')
add_para('6.1. The Company is duly incorporated and in good standing under the laws of Vietnam.')
add_para('6.2. The execution of this SAFE has been duly authorised by all necessary corporate action.')
add_para('6.3. This SAFE does not conflict with any agreement, obligation, or order binding on the Company or the Founder.')
add_para('6.4. There is no litigation, arbitration, or regulatory proceeding pending or threatened against the Company that could materially affect the Company\'s ability to perform its obligations under this SAFE.')
add_para('6.5. The Founder shall remain actively involved in the management and operations of the Company for a minimum period of three (3) years from the date of this SAFE.')
add_para('6.6. The Wallet designated for receipt and custody of the Purchase Amount is owned and controlled solely by the Company.')

# --- Section 7: Investor Warranties ---
add_heading_text('7. INVESTOR REPRESENTATIONS AND WARRANTIES', level=1)
add_para('Each Investor represents and warrants that:')
add_para('7.1. The Investor has full legal capacity to enter into this SAFE.')
add_para('7.2. The Investor is acquiring this SAFE for investment purposes and not with a view to distribution or resale.')
add_para('7.3. The Investor understands that this SAFE involves a high degree of risk and that no assurance can be given that the investment will be profitable.')
add_para('7.4. The Investor has had the opportunity to ask questions and receive answers from the Company regarding the terms and conditions of this SAFE and the business of the Company.')
add_para('7.5. The Investor understands the risks associated with digital asset transactions, including but not limited to the risk of sending USDC to an incorrect wallet address.')

# --- Section 8: Confidentiality ---
add_heading_text('8. CONFIDENTIALITY', level=1)
add_para('8.1. Each party shall keep confidential all information received from the other party in connection with this SAFE, including the existence and terms of this SAFE.')
add_para('8.2. Confidential information may be disclosed (a) to a party\'s professional advisors, officers, directors, and affiliates on a need-to-know basis, or (b) as required by law, regulation, or legal process.')

# --- Section 9: Governing Law ---
add_heading_text('9. GOVERNING LAW AND DISPUTE RESOLUTION', level=1)
p = doc.add_paragraph()
run = p.add_run('9.1. Governing Law.')
run.bold = True
p.add_run(' This SAFE shall be governed by and construed in accordance with the laws of the Republic of Singapore.')

p = doc.add_paragraph()
run = p.add_run('9.2. Dispute Resolution.')
run.bold = True
p.add_run(' Any dispute arising out of or in connection with this SAFE, including any question regarding its existence, validity or termination, shall be referred to and finally resolved by arbitration administered by the Singapore International Arbitration Centre ("SIAC") in accordance with the SIAC Rules for the time being in force. The seat of arbitration shall be Singapore. The tribunal shall consist of one (1) arbitrator. The language of the arbitration shall be English.')

# --- Section 10: Miscellaneous ---
add_heading_text('10. MISCELLANEOUS', level=1)
add_para('10.1. Each party shall bear its own costs and expenses in connection with the negotiation and execution of this SAFE.')
add_para('10.2. Any amendment to this SAFE must be in writing and signed by all parties.')
add_para('10.3. This SAFE constitutes the entire agreement between the parties with respect to the subject matter hereof.')
add_para('10.4. The Investors may not assign or transfer this SAFE without the prior written consent of the Company, except to an affiliate or family member of either Investor.')
add_para('10.5. If any provision of this SAFE is held to be invalid or unenforceable, the remaining provisions shall continue in full force and effect.')

# --- Signature Block ---
doc.add_page_break()
add_heading_text('IN WITNESS WHEREOF', level=1)
add_para('The parties have executed this SAFE as of the date first written above.')

add_bold_para('THE COMPANY:')
add_para('FYSTACK LABS COMPANY LIMITED')
add_para('Signature: ____________________________')
add_para('Name: Thi Nguyen Dang Anh')
add_para('Title: Founder & Director')
add_para('Date: ____________________________')

add_para('')
add_bold_para('INVESTOR 1:')
add_para('Signature: ____________________________')
add_para('Name: Rafael Pedrola')
add_para('Passport No.: ____________________________')
add_para('Date: ____________________________')

add_para('')
add_bold_para('INVESTOR 2:')
add_para('Signature: ____________________________')
add_para('Name: Tran Jade Pedrola')
add_para('Passport No.: ____________________________')
add_para('Date: ____________________________')

# --- Schedule A ---
doc.add_page_break()
add_heading_text('SCHEDULE A — INVESTMENT DETAILS', level=1)

table = doc.add_table(rows=8, cols=2)
table.style = 'Table Grid'
table.alignment = WD_TABLE_ALIGNMENT.CENTER

data = [
    ('Item', 'Details'),
    ('Purchase Amount', 'USDC 25,000'),
    ('Valuation Cap', 'USD $8,000,000'),
    ('Payment Method', 'USDC on Solana'),
    ('Wallet Address', '[________]'),
    ('Closing Date', '[________]'),
    ('Investor 1 Share', '[___]% of Purchase Amount'),
    ('Investor 2 Share', '[___]% of Purchase Amount'),
]

for i, (col1, col2) in enumerate(data):
    row = table.rows[i]
    row.cells[0].text = col1
    row.cells[1].text = col2
    if i == 0:
        for cell in row.cells:
            for paragraph in cell.paragraphs:
                for run in paragraph.runs:
                    run.bold = True

output_path = '/home/cody/Documents/personal/fystack/sale-agents/proposals/rafael_safe_agreement.docx'
doc.save(output_path)
print(f'Saved to {output_path}')
