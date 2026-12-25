import sys
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_deck():
    prs = Presentation()
    # 16:9 Widescreen standard
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    blank_layout = prs.slide_layouts[6] # Blank slide

    # Theme Colors
    COLOR_PRIMARY = RGBColor(30, 58, 138)     # Deep Navy Blue (#1E3A8A)
    COLOR_SECONDARY = RGBColor(14, 116, 144)  # Ocean Blue (#0E7490)
    COLOR_ACCENT = RGBColor(16, 185, 129)     # Emerald Green (#10B981)
    COLOR_DARK = RGBColor(15, 23, 42)         # Slate 900
    COLOR_LIGHT_BG = RGBColor(248, 250, 252)  # Slate 50
    COLOR_CARD_BG = RGBColor(255, 255, 255)   # White
    COLOR_TEXT_MAIN = RGBColor(30, 41, 59)    # Slate 800
    COLOR_TEXT_MUTED = RGBColor(100, 116, 139)# Slate 500
    COLOR_WHITE = RGBColor(255, 255, 255)

    def set_slide_background(slide, color):
        bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        bg.fill.solid()
        bg.fill.fore_color.rgb = color
        bg.line.fill.background()
        return bg

    def add_header(slide, title_text, category_text="CAMPUS GRIEVANCE PORTAL"):
        # Category / Tag
        tag_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.5), Inches(0.4))
        tf_tag = tag_box.text_frame
        tf_tag.word_wrap = True
        p_tag = tf_tag.paragraphs[0]
        p_tag.text = category_text.upper()
        p_tag.font.size = Pt(11)
        p_tag.font.bold = True
        p_tag.font.color.rgb = COLOR_SECONDARY

        # Title
        title_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.7), Inches(11.5), Inches(0.8))
        tf_title = title_box.text_frame
        tf_title.word_wrap = True
        p_title = tf_title.paragraphs[0]
        p_title.text = title_text
        p_title.font.size = Pt(26)
        p_title.font.bold = True
        p_title.font.color.rgb = COLOR_PRIMARY

        # Divider line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(1.5), Inches(11.733), Inches(0.04))
        line.fill.solid()
        line.fill.fore_color.rgb = RGBColor(226, 232, 240)
        line.line.fill.background()

    # ==================== SLIDE 1: TITLE SLIDE ====================
    slide1 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide1, COLOR_DARK)

    # Decorative header strip
    strip = slide1.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.15))
    strip.fill.solid()
    strip.fill.fore_color.rgb = COLOR_ACCENT
    strip.line.fill.background()

    # Title & Subtitle box
    tbox = slide1.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.333), Inches(3.0))
    tf1 = tbox.text_frame
    tf1.word_wrap = True
    
    p0 = tf1.paragraphs[0]
    p0.text = "COLLEGE MAJOR PROJECT PRESENTATION"
    p0.font.size = Pt(14)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_ACCENT
    p0.space_after = Pt(14)

    p1 = tf1.add_paragraph()
    p1.text = "Campus Grievance Portal"
    p1.font.size = Pt(44)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_WHITE
    p1.space_after = Pt(12)

    p2 = tf1.add_paragraph()
    p2.text = "An Automated, Confidential & Secure Redressal Management System with Smart Anonymity & Multi-Channel OTP Authentication"
    p2.font.size = Pt(18)
    p2.font.color.rgb = RGBColor(203, 213, 225)

    # Details Card at bottom
    cbox = slide1.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(1.0), Inches(5.2), Inches(11.333), Inches(1.5))
    cbox.fill.solid()
    cbox.fill.fore_color.rgb = RGBColor(30, 41, 59)
    cbox.line.color.rgb = RGBColor(51, 65, 85)

    det_box = slide1.shapes.add_textbox(Inches(1.3), Inches(5.4), Inches(10.7), Inches(1.2))
    dtf = det_box.text_frame
    
    dp1 = dtf.paragraphs[0]
    dp1.text = "• Domain: Web Application & Full-Stack Development"
    dp1.font.size = Pt(14)
    dp1.font.color.rgb = COLOR_WHITE

    dp2 = dtf.add_paragraph()
    dp2.text = "• Technology Stack: Spring Boot 3.2, Java 17, JPA/Hibernate, H2 In-Memory DB, JavaScript & HTML5"
    dp2.font.size = Pt(14)
    dp2.font.color.rgb = RGBColor(148, 163, 184)

    # ==================== SLIDE 2: INTRODUCTION & BACKGROUND ====================
    slide2 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide2, COLOR_LIGHT_BG)
    add_header(slide2, "Introduction & Project Background")

    # Card 1: Context
    card1 = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    card1.fill.solid()
    card1.fill.fore_color.rgb = COLOR_CARD_BG
    card1.line.color.rgb = RGBColor(226, 232, 240)

    ctb1 = slide2.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.4))
    ctf1 = ctb1.text_frame
    ctf1.word_wrap = True
    
    cp1 = ctf1.paragraphs[0]
    cp1.text = "Campus Life Realities"
    cp1.font.size = Pt(20)
    cp1.font.bold = True
    cp1.font.color.rgb = COLOR_PRIMARY
    cp1.space_after = Pt(12)

    bullets1 = [
        "Higher education campuses house thousands of students across hostels, departments, canteens, and transport facilities.",
        "Students frequently encounter issues related to academics, basic amenities, harassment, or infrastructure.",
        "UGC guidelines mandate institutional grievance redressal cells in every accredited college & university."
    ]
    for b in bullets1:
        p = ctf1.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(14)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # Card 2: Need for Digitalization
    card2 = slide2.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    card2.fill.solid()
    card2.fill.fore_color.rgb = COLOR_CARD_BG
    card2.line.color.rgb = RGBColor(226, 232, 240)

    ctb2 = slide2.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.1), Inches(4.4))
    ctf2 = ctb2.text_frame
    ctf2.word_wrap = True
    
    cp2 = ctf2.paragraphs[0]
    cp2.text = "Why Digital Redressal?"
    cp2.font.size = Pt(20)
    cp2.font.bold = True
    cp2.font.color.rgb = COLOR_SECONDARY
    cp2.space_after = Pt(12)

    bullets2 = [
        "Empower Students: Provides a 24/7 direct communication channel between students and management.",
        "Eliminate Fear: Assures students that sensitive issues (ragging, threats) won't result in identity leakage.",
        "Accountability: Clear audit trail of complaints, timestamps, and real-time resolution statuses.",
        "Zero Paperwork: Eco-friendly, automated record maintenance and instant ticket lifecycle management."
    ]
    for b in bullets2:
        p = ctf2.add_paragraph()
        p.text = "• " + b
        p.font.size = Pt(14)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # ==================== SLIDE 3: PROBLEM STATEMENT ====================
    slide3 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide3, COLOR_LIGHT_BG)
    add_header(slide3, "Problem Statement & Existing System Challenges")

    probs = [
        ("Traditional Suggestion Boxes", "Physical boxes placed in corridors are rarely checked, prone to vandalism, and offer zero tracking or feedback for the student.", RGBColor(239, 68, 68)),
        ("Fear of Identity Exposure", "Victims of ragging or harassment hesitate to report due to fear of academic backlash, peer intimidation, or lack of guaranteed anonymity.", RGBColor(245, 158, 11)),
        ("Email Clutter & Lost Tickets", "Email complaints get buried in administrative inboxes without ticket numbers, category routing, or systematic follow-ups.", RGBColor(59, 130, 246)),
        ("Password Fatigue & Security Risks", "Remembering complex passwords for seldom-used portals leads to forgotten credentials and account abandonment.", RGBColor(139, 92, 246))
    ]

    for i, (title, desc, color) in enumerate(probs):
        x = Inches(0.8 + (i % 2) * 5.9)
        y = Inches(1.8 + (i // 2) * 2.5)

        card = slide3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(5.6), Inches(2.2))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = color
        card.line.width = Pt(1.5)

        tb = slide3.shapes.add_textbox(x + Inches(0.3), y + Inches(0.2), Inches(5.0), Inches(1.8))
        tf = tb.text_frame
        tf.word_wrap = True

        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(18)
        pt.font.bold = True
        pt.font.color.rgb = color
        pt.space_after = Pt(6)

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(13)
        pd.font.color.rgb = COLOR_TEXT_MAIN

    # ==================== SLIDE 4: OBJECTIVES & PROPOSED SOLUTION ====================
    slide4 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide4, COLOR_LIGHT_BG)
    add_header(slide4, "Objectives & Proposed System Architecture")

    objs = [
        ("1. Passwordless OTP Authentication", "Students authenticate securely using Email OTP (via Gmail SMTP) or Mobile/WhatsApp verification without memorizing passwords."),
        ("2. Smart Anti-Ragging Anonymity", "Automated heuristic keyword engine scans complaints. If harassment keywords are detected, student identity is masked to 'Anonymous' automatically."),
        ("3. Role-Based Administrative Control", "Dedicated portal for administration to review, categorize, trigger follow-ups, resolve, or manage complaints with instant status reflection."),
        ("4. Lightweight & Highly Responsive", "Built with Spring Boot REST backend and zero-dependency HTML5/JS frontend for lightning-fast responsiveness across devices.")
    ]

    for i, (title, desc) in enumerate(objs):
        y = Inches(1.8 + i * 1.25)
        card = slide4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), y, Inches(11.733), Inches(1.05))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = RGBColor(226, 232, 240)

        badge = slide4.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), y, Inches(0.2), Inches(1.05))
        badge.fill.solid()
        badge.fill.fore_color.rgb = COLOR_PRIMARY
        badge.line.fill.background()

        tb = slide4.shapes.add_textbox(Inches(1.2), y + Inches(0.12), Inches(11.1), Inches(0.8))
        tf = tb.text_frame
        tf.word_wrap = True

        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(16)
        pt.font.bold = True
        pt.font.color.rgb = COLOR_PRIMARY
        pt.space_after = Pt(3)

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(13)
        pd.font.color.rgb = COLOR_TEXT_MAIN

    # ==================== SLIDE 5: SYSTEM ARCHITECTURE & DATA FLOW ====================
    slide5 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide5, COLOR_LIGHT_BG)
    add_header(slide5, "System Architecture & 3-Tier Layering")

    layers = [
        ("Presentation Layer (Frontend)", ["HTML5, CSS3 Modern Flex/Grid Layout", "Vanilla JavaScript (Fetch API & DOM)", "Smart Client-Side Keyword Scanner", "Responsive Mobile/Desktop UI"], COLOR_PRIMARY),
        ("Application Layer (Backend)", ["Spring Boot 3.2.0 Web Application", "RESTful Controllers & Endpoints (/api/*)", "JavaMailSender (Gmail SMTP Engine)", "CORS Support & In-Memory OTP Store"], COLOR_SECONDARY),
        ("Persistence Layer (Database)", ["Spring Data JPA & Hibernate ORM", "H2 In-Memory Relational Database", "Schema auto-generation & queries", "Zero-config embedded performance"], COLOR_ACCENT)
    ]

    for i, (name, items, col) in enumerate(layers):
        x = Inches(0.8 + i * 4.0)
        card = slide5.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, Inches(1.8), Inches(3.7), Inches(4.8))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = col
        card.line.width = Pt(2)

        tb = slide5.shapes.add_textbox(x + Inches(0.25), Inches(2.0), Inches(3.2), Inches(4.3))
        tf = tb.text_frame
        tf.word_wrap = True

        pt = tf.paragraphs[0]
        pt.text = name
        pt.font.size = Pt(17)
        pt.font.bold = True
        pt.font.color.rgb = col
        pt.space_after = Pt(14)

        for it in items:
            p = tf.add_paragraph()
            p.text = "✔  " + it
            p.font.size = Pt(13)
            p.font.color.rgb = COLOR_TEXT_MAIN
            p.space_after = Pt(10)

    # ==================== SLIDE 6: TECHNICAL SPECIFICATIONS ====================
    slide6 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide6, COLOR_LIGHT_BG)
    add_header(slide6, "Technical Stack & Tools Used")

    tech_data = [
        ("Component", "Technology / Framework", "Role & Justification"),
        ("Programming Language", "Java 17 (OpenJDK Temurin)", "Type-safe, robust, enterprise-grade backend runtime"),
        ("Backend Framework", "Spring Boot 3.2.0", "Microservice-ready, rapid development, embedded Tomcat"),
        ("Data Persistence", "Spring Data JPA / Hibernate", "Object-Relational Mapping (ORM) and automated queries"),
        ("Database Engine", "H2 Database Engine", "Fast, lightweight in-memory SQL database for easy evaluation"),
        ("Mailing Service", "Spring Mail (Gmail SMTP)", "Real-time OTP dispatch directly to student inboxes"),
        ("Frontend Technologies", "HTML5, CSS3, JavaScript ES6+", "Fast page load, no heavy npm dependencies, native Fetch"),
        ("Build & Dependencies", "Apache Maven 3.9.6", "Standardized lifecycle management & dependency resolution")
    ]

    table_shape = slide6.shapes.add_table(len(tech_data), 3, Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.8))
    table = table_shape.table
    table.columns[0].width = Inches(2.8)
    table.columns[1].width = Inches(3.8)
    table.columns[2].width = Inches(5.133)

    for r_idx, row in enumerate(tech_data):
        for c_idx, val in enumerate(row):
            cell = table.cell(r_idx, c_idx)
            cell.text = val
            p = cell.text_frame.paragraphs[0]
            p.font.size = Pt(12 if r_idx > 0 else 13)
            if r_idx == 0:
                p.font.bold = True
                p.font.color.rgb = COLOR_WHITE
                cell.fill.solid()
                cell.fill.fore_color.rgb = COLOR_PRIMARY
            else:
                p.font.color.rgb = COLOR_TEXT_MAIN
                cell.fill.solid()
                cell.fill.fore_color.rgb = RGBColor(241, 245, 249) if r_idx % 2 == 1 else COLOR_WHITE

    # ==================== SLIDE 7: KEY HIGHLIGHT - SMART ANONYMITY ====================
    slide7 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide7, COLOR_LIGHT_BG)
    add_header(slide7, "Key Innovation: Smart Anti-Ragging Anonymity")

    # Left box: Explanation
    card_l = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    card_l.fill.solid()
    card_l.fill.fore_color.rgb = COLOR_CARD_BG
    card_l.line.color.rgb = RGBColor(226, 232, 240)

    tbl = slide7.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.3))
    tfl = tbl.text_frame
    tfl.word_wrap = True

    p = tfl.paragraphs[0]
    p.text = "How Smart Anonymity Works"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY
    p.space_after = Pt(12)

    pts = [
        "Real-Time Keyword Listener: An `oninput` event actively monitors the complaint text box.",
        "Keyword Lexicon: Matches terms like 'ragging', 'harassment', 'threat', 'bully', 'abuse', 'senior'.",
        "Visual Privacy Indicator: Instant UI badge alerts student: '🔒 Sensitive keywords detected: Identity hidden'.",
        "Backend Protection: Even if student entered their roll number/email, identity is masked in admin logs as 'Anonymous' upon submission."
    ]
    for pt in pts:
        p = tfl.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(13)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(8)

    # Right box: Code Snippet / Mechanism Preview
    card_r = slide7.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    card_r.fill.solid()
    card_r.fill.fore_color.rgb = COLOR_DARK
    card_r.line.fill.background()

    tbr = slide7.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.1), Inches(4.3))
    tfr = tbr.text_frame
    tfr.word_wrap = True

    p = tfr.paragraphs[0]
    p.text = "Code Implementation Logic"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = COLOR_ACCENT
    p.space_after = Pt(10)

    code_lines = [
        "// Frontend Sensitive Keyword Array",
        "const sensitiveKeywords = [",
        "  'ragging', 'harassment', 'threat',",
        "  'blackmail', 'abuse', 'mentaltorture'",
        "];",
        "",
        "// Heuristic matching",
        "const isSensitive = sensitiveKeywords.some(",
        "  kw => desc.includes(kw)",
        ");",
        "if (isSensitive) {",
        "  studentEmail = 'Anonymous';",
        "  privacyNotice.style.display = 'block';",
        "}"
    ]
    for cl in code_lines:
        p = tfr.add_paragraph()
        p.text = cl
        p.font.size = Pt(11)
        p.font.name = "Consolas"
        p.font.color.rgb = RGBColor(226, 232, 240)

    # ==================== SLIDE 8: DUAL ROLE MODULES ====================
    slide8 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide8, COLOR_LIGHT_BG)
    add_header(slide8, "Portal Modules: Student vs. Admin Workflows")

    # Module 1
    m1 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(5.6), Inches(4.8))
    m1.fill.solid()
    m1.fill.fore_color.rgb = COLOR_CARD_BG
    m1.line.color.rgb = COLOR_PRIMARY

    tb1 = slide8.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.0), Inches(4.3))
    tf1 = tb1.text_frame
    tf1.word_wrap = True

    p = tf1.paragraphs[0]
    p.text = "Student Dashboard Module"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY
    p.space_after = Pt(12)

    s_items = [
        "OTP Login: Seamless authentication with email or mobile.",
        "Categorized Submissions: Select from Ragging, Academics, Hostel, Mess, Library, or Other.",
        "Identity Safety: Automated or optional identity masking.",
        "Live Feedback: Immediate acknowledgment upon successful submission to REST backend."
    ]
    for it in s_items:
        p = tf1.add_paragraph()
        p.text = "✔  " + it
        p.font.size = Pt(13)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # Module 2
    m2 = slide8.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(6.8), Inches(1.8), Inches(5.7), Inches(4.8))
    m2.fill.solid()
    m2.fill.fore_color.rgb = COLOR_CARD_BG
    m2.line.color.rgb = COLOR_SECONDARY

    tb2 = slide8.shapes.add_textbox(Inches(7.1), Inches(2.0), Inches(5.1), Inches(4.3))
    tf2 = tb2.text_frame
    tf2.word_wrap = True

    p = tf2.paragraphs[0]
    p.text = "Admin Control Dashboard"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = COLOR_SECONDARY
    p.space_after = Pt(12)

    a_items = [
        "Secure Admin Gate: Protected by administrator credentials.",
        "Grievance Data Grid: Real-time table displaying ID, Student / Anon status, Category, & Description.",
        "Status Lifecycle Controller: Update status between Pending, Follow-up, and Resolved.",
        "Ticket Deletion: Ability to purge redundant or resolved issues."
    ]
    for it in a_items:
        p = tf2.add_paragraph()
        p.text = "✔  " + it
        p.font.size = Pt(13)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # ==================== SLIDE 9: DATABASE SCHEMA & ENTITIES ====================
    slide9 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide9, COLOR_LIGHT_BG)
    add_header(slide9, "Database Design & Entity Relationship")

    # Schema Card
    sc = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.8), Inches(1.8), Inches(6.5), Inches(4.8))
    sc.fill.solid()
    sc.fill.fore_color.rgb = COLOR_CARD_BG
    sc.line.color.rgb = RGBColor(226, 232, 240)

    sct = slide9.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(6.0), Inches(4.3))
    sctf = sct.text_frame
    sctf.word_wrap = True

    p = sctf.paragraphs[0]
    p.text = "Grievance Table Schema"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = COLOR_PRIMARY
    p.space_after = Pt(10)

    fields = [
        ("id", "BIGINT (Primary Key, Auto-increment)", "Unique identifier for each complaint ticket"),
        ("studentEmail", "VARCHAR(255)", "Email ID of student, or 'Anonymous'"),
        ("category", "VARCHAR(100)", "Department/Category (Hostel, Ragging, etc.)"),
        ("description", "TEXT / VARCHAR", "Complete problem description entered by student"),
        ("status", "VARCHAR(50)", "Current status: 'Pending', 'Follow-up', 'Resolved'")
    ]
    for col, typ, desc in fields:
        p = sctf.add_paragraph()
        p.text = f"• {col} : {typ}"
        p.font.bold = True
        p.font.size = Pt(12)
        p.font.color.rgb = COLOR_PRIMARY
        p_sub = sctf.add_paragraph()
        p_sub.text = f"    └ {desc}"
        p_sub.font.size = Pt(11)
        p_sub.font.color.rgb = COLOR_TEXT_MUTED
        p_sub.space_after = Pt(4)

    # In-memory Store Card
    ims = slide9.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(7.7), Inches(1.8), Inches(4.8), Inches(4.8))
    ims.fill.solid()
    ims.fill.fore_color.rgb = COLOR_CARD_BG
    ims.line.color.rgb = COLOR_ACCENT

    imst = slide9.shapes.add_textbox(Inches(8.0), Inches(2.0), Inches(4.2), Inches(4.3))
    imstf = imst.text_frame
    imstf.word_wrap = True

    p = imstf.paragraphs[0]
    p.text = "Authentication Store"
    p.font.size = Pt(20)
    p.font.bold = True
    p.font.color.rgb = COLOR_ACCENT
    p.space_after = Pt(10)

    pts = [
        "In-Memory OTP Hash Map: Key-Value pairing between student identifier (Email/Mobile) and 4-digit numeric OTP.",
        "Automatic Invalidation: Once an OTP is verified at `/api/verify-otp`, it is instantly purged from memory (`otpStorage.remove(key)`).",
        "Prevents Replay Attacks: Single-use OTP token lifecycle guarantees zero re-use vulnerabilities."
    ]
    for pt in pts:
        p = imstf.add_paragraph()
        p.text = "• " + pt
        p.font.size = Pt(13)
        p.font.color.rgb = COLOR_TEXT_MAIN
        p.space_after = Pt(10)

    # ==================== SLIDE 10: FUTURE ENHANCEMENTS ====================
    slide10 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide10, COLOR_LIGHT_BG)
    add_header(slide10, "Future Enhancements & Scope")

    futures = [
        ("SMS Gateway API Integration", "Incorporate commercial SMS gateways (Fast2SMS / Twilio) for direct cellular SMS delivery to mobile numbers.", COLOR_PRIMARY),
        ("Document & Image Attachment", "Allow students to upload photo/video proofs or PDFs supporting their complaints with secure cloud storage.", COLOR_SECONDARY),
        ("SLA Timers & Auto-Escalation", "Implement automatic escalation to the College Principal or Dean if a critical ticket remains unresolved after 48 hours.", COLOR_ACCENT),
        ("AI Sentiment & Priority Scoring", "Utilize NLP models (e.g., Gemini API) to classify complaint urgency and prioritize severe grievances automatically.", RGBColor(139, 92, 246))
    ]

    for i, (title, desc, col) in enumerate(futures):
        x = Inches(0.8 + (i % 2) * 5.9)
        y = Inches(1.8 + (i // 2) * 2.5)

        card = slide10.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, x, y, Inches(5.6), Inches(2.2))
        card.fill.solid()
        card.fill.fore_color.rgb = COLOR_CARD_BG
        card.line.color.rgb = col
        card.line.width = Pt(1.5)

        tb = slide10.shapes.add_textbox(x + Inches(0.3), y + Inches(0.2), Inches(5.0), Inches(1.8))
        tf = tb.text_frame
        tf.word_wrap = True

        pt = tf.paragraphs[0]
        pt.text = title
        pt.font.size = Pt(17)
        pt.font.bold = True
        pt.font.color.rgb = col
        pt.space_after = Pt(6)

        pd = tf.add_paragraph()
        pd.text = desc
        pd.font.size = Pt(13)
        pd.font.color.rgb = COLOR_TEXT_MAIN

    # ==================== SLIDE 11: CONCLUSION & THANK YOU ====================
    slide11 = prs.slides.add_slide(blank_layout)
    set_slide_background(slide11, COLOR_DARK)

    # Top accent line
    strip2 = slide11.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(0.15))
    strip2.fill.solid()
    strip2.fill.fore_color.rgb = COLOR_ACCENT
    strip2.line.fill.background()

    tb_c = slide11.shapes.add_textbox(Inches(1.5), Inches(1.8), Inches(10.333), Inches(4.5))
    tfc = tb_c.text_frame
    tfc.word_wrap = True

    p0 = tfc.paragraphs[0]
    p0.text = "CONCLUSION & SUMMARY"
    p0.font.size = Pt(16)
    p0.font.bold = True
    p0.font.color.rgb = COLOR_ACCENT
    p0.space_after = Pt(12)

    p1 = tfc.add_paragraph()
    p1.text = "Campus Grievance Portal"
    p1.font.size = Pt(36)
    p1.font.bold = True
    p1.font.color.rgb = COLOR_WHITE
    p1.space_after = Pt(16)

    bullets_conc = [
        "Successfully bridges communication gap between campus management and students.",
        "Combines security, ease-of-use with passwordless OTP, and proactive anti-ragging privacy protection.",
        "Demonstrates modern full-stack web engineering principles using Spring Boot and responsive frontend design."
    ]
    for b in bullets_conc:
        p = tfc.add_paragraph()
        p.text = "✔  " + b
        p.font.size = Pt(16)
        p.font.color.rgb = RGBColor(226, 232, 240)
        p.space_after = Pt(10)

    p_end = tfc.add_paragraph()
    p_end.text = "\nThank You! Open for Questions & Demonstration."
    p_end.font.size = Pt(22)
    p_end.font.bold = True
    p_end.font.color.rgb = COLOR_ACCENT

    # Save presentation
    output_path = r"c:\Users\admin\OneDrive\Desktop\college\Campus_Grievance_Portal_Presentation.pptx"
    prs.save(output_path)
    print(f"Presentation saved successfully to: {output_path}")

if __name__ == "__main__":
    create_deck()

