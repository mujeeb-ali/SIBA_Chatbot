"""
Add comprehensive scholarship information to Sukkur IBA Chatbot
Including STHP, NHP/NTHP, and all other scholarship programs
"""

import pandas as pd
import os
from datetime import datetime

# Create backup first
backup_file = f'data/Chatbot_Dataset_bilingual_BACKUP_{datetime.now().strftime("%Y%m%d_%H%M%S")}.csv'
os.makedirs('data', exist_ok=True)

# Load existing dataset
df = pd.read_csv('data/Chatbot_Dataset_bilingual.csv')
print(f"✅ Current dataset loaded: {len(df)} rows")

# Backup
df.to_csv(backup_file, index=False, encoding='utf-8-sig')
print(f"💾 Backup created: {backup_file}")

# NEW COMPREHENSIVE SCHOLARSHIP DATA
scholarship_data = [
    # ==================== SINDH TALENT HUNT PROGRAM (STHP) ====================
    {
        'question': 'What is STHP?',
        'answer': '''🎓 <b>Sindh Talent Hunt Program (STHP)</b><br><br>
STHP is a <b>Government of Sindh initiative</b> launched by Sukkur IBA University to identify and nurture talented students from underprivileged backgrounds across Sindh province.<br><br>

<b>🎯 Program Objectives:</b><br>
• Provide free quality education to deserving students<br>
• Bridge educational gap between urban and rural areas<br>
• Identify hidden talent from remote areas of Sindh<br>
• Promote merit-based education in interior Sindh<br><br>

<b>💰 Scholarship Benefits:</b><br>
✅ <b>100% tuition fee waiver</b> for entire degree duration<br>
✅ Free books and study materials<br>
✅ Monthly stipend for living expenses<br>
✅ Priority hostel accommodation (if available)<br>
✅ Access to all university facilities<br><br>

<b>📌 Eligibility Criteria:</b><br>
• Domicile of Sindh province (mandatory)<br>
• Intermediate/FSc with minimum 60% marks<br>
• Family income below Rs. 50,000/month<br>
• Pass STHP entrance test conducted by Sukkur IBA<br>
• Must demonstrate financial need<br><br>

<b>📚 Available Programs:</b><br>
Students can study in ANY undergraduate program:<br>
• BBA (Business Administration)<br>
• BS Computer Science / Software Engineering<br>
• BS Mathematics<br>
• BE Electrical / Computer Systems Engineering<br>
• BS Accounting & Finance<br>
• B.Ed (Education)<br>
• BS Media & Communication<br><br>

<b>📅 Application Process:</b><br>
1. Online application at www.iba-suk.edu.pk/sthp<br>
2. Submit income certificate and domicile<br>
3. Appear in STHP written test<br>
4. Interview for shortlisted candidates<br>
5. Final merit list announcement<br><br>

<b>📞 Contact for STHP:</b><br>
Phone: 071-5644000-05 ext. 1401<br>
Email: admissions@iba-suk.edu.pk<br>
Website: www.iba-suk.edu.pk''',
        'language': 'english'
    },
    {
        'question': 'STHP kya hai?',
        'answer': '''🎓 <b>Sindh Talent Hunt Program (STHP)</b><br><br>
STHP ek <b>Government of Sindh ka initiative</b> hai jo Sukkur IBA University ne shuru kiya hai. Yeh program Sindh province ke underprivileged backgrounds se talented students ko identify aur nurture karta hai.<br><br>

<b>🎯 Program Ke Maqasad:</b><br>
• Deserving students ko free quality education dena<br>
• Urban aur rural areas ke darmiyan educational gap ko kam karna<br>
• Sindh ke remote areas se hidden talent ko dhoondhna<br>
• Interior Sindh mein merit-based education ko promote karna<br><br>

<b>💰 Scholarship Ke Fayde:</b><br>
✅ <b>Poori degree ke liye 100% tuition fee waiver</b><br>
✅ Books aur study materials bilkul free<br>
✅ Living expenses ke liye monthly stipend<br>
✅ Priority hostel accommodation (agar available ho)<br>
✅ University ki tamam facilities ka access<br><br>

<b>📌 Eligibility Criteria:</b><br>
• Sindh province ka domicile (zaroori)<br>
• Intermediate/FSc mein minimum 60% marks<br>
• Family income Rs. 50,000/month se kam<br>
• Sukkur IBA ka STHP entrance test pass karna zaroori<br>
• Financial need demonstrate karni hogi<br><br>

<b>📚 Available Programs:</b><br>
Students KISI BHI undergraduate program mein parh sakte hain:<br>
• BBA (Business Administration)<br>
• BS Computer Science / Software Engineering<br>
• BS Mathematics<br>
• BE Electrical / Computer Systems Engineering<br>
• BS Accounting & Finance<br>
• B.Ed (Education)<br>
• BS Media & Communication<br><br>

<b>📅 Application Process:</b><br>
1. www.iba-suk.edu.pk/sthp par online application karen<br>
2. Income certificate aur domicile submit karen<br>
3. STHP written test mein appear hon<br>
4. Shortlisted candidates ka interview hoga<br>
5. Final merit list announce hogi<br><br>

<b>📞 STHP Ke Liye Contact:</b><br>
Phone: 071-5644000-05 ext. 1401<br>
Email: admissions@iba-suk.edu.pk<br>
Website: www.iba-suk.edu.pk''',
        'language': 'urdu'
    },
    {
        'question': 'How to apply for Sindh Talent Hunt Program?',
        'answer': '''📋 <b>STHP Application Process (Step-by-Step)</b><br><br>

<b>🔹 Step 1: Check Eligibility</b><br>
✅ Sindh domicile holder<br>
✅ Intermediate/FSc with 60%+ marks<br>
✅ Family income below Rs. 50,000/month<br>
✅ Age: 16-22 years<br><br>

<b>🔹 Step 2: Prepare Documents</b><br>
📄 Required documents:<br>
• Intermediate/FSc certificates & marksheets<br>
• CNIC copy (yours and parents')<br>
• Domicile certificate (Sindh)<br>
• Income certificate from Assistant Commissioner<br>
• Recent passport-size photographs (6 copies)<br>
• Bank account details (for stipend)<br><br>

<b>🔹 Step 3: Online Application</b><br>
1. Visit: www.iba-suk.edu.pk/admissions<br>
2. Click on "STHP Application Portal"<br>
3. Create account with email & phone<br>
4. Fill complete application form carefully<br>
5. Upload scanned documents (PDF format)<br>
6. Pay application fee: Rs. 1,000 (online/bank)<br>
7. Submit and print application form<br><br>

<b>🔹 Step 4: Written Test</b><br>
• Test date announced on website<br>
• Test centers: Sukkur, Larkana, Hyderabad, Karachi<br>
• Subjects: English, Math, General Knowledge, IQ<br>
• Duration: 2 hours<br>
• Bring original CNIC & admit card<br><br>

<b>🔹 Step 5: Interview (If Shortlisted)</b><br>
• Only top performers called for interview<br>
• Panel interview at Sukkur IBA main campus<br>
• Assessment: Academic potential, motivation, financial need<br>
• Bring all original documents<br><br>

<b>🔹 Step 6: Merit List & Admission</b><br>
• Final merit list posted on website<br>
• Selected students notified via email/SMS<br>
• Complete admission formalities<br>
• Sign scholarship agreement<br><br>

<b>📅 Important Dates (Typical Cycle):</b><br>
• Applications Open: June - July<br>
• Written Test: August<br>
• Interviews: September<br>
• Final Merit List: September<br>
• Classes Start: October (Fall semester)<br><br>

<b>📞 Help & Queries:</b><br>
Admissions Office: 071-5644218, 071-5644276<br>
Email: admissions@iba-suk.edu.pk<br>
STHP Helpline: 071-5644000-05 ext. 1401''',
        'language': 'english'
    },
    {
        'question': 'STHP mein kaise apply karen?',
        'answer': '''📋 <b>STHP Application Process (Qadam-ba-Qadam)</b><br><br>

<b>🔹 Qadam 1: Eligibility Check Karen</b><br>
✅ Sindh domicile holder hona zaroori<br>
✅ Intermediate/FSc mein 60%+ marks<br>
✅ Family ki income Rs. 50,000/month se kam<br>
✅ Umar: 16-22 saal<br><br>

<b>🔹 Qadam 2: Documents Tayyar Karen</b><br>
📄 Zaroori documents:<br>
• Intermediate/FSc ke certificates aur marksheets<br>
• Apna aur parents ka CNIC copy<br>
• Domicile certificate (Sindh)<br>
• Assistant Commissioner se income certificate<br>
• Recent passport-size photos (6 copies)<br>
• Bank account details (stipend ke liye)<br><br>

<b>🔹 Qadam 3: Online Application</b><br>
1. www.iba-suk.edu.pk/admissions par jayen<br>
2. "STHP Application Portal" par click karen<br>
3. Email aur phone se account banayen<br>
4. Application form dikkat se bharen<br>
5. Scanned documents upload karen (PDF format)<br>
6. Application fee Rs. 1,000 pay karen (online/bank)<br>
7. Submit karen aur form print karen<br><br>

<b>🔹 Qadam 4: Written Test</b><br>
• Test ki date website par announce hogi<br>
• Test centers: Sukkur, Larkana, Hyderabad, Karachi<br>
• Subjects: English, Math, General Knowledge, IQ<br>
• Waqt: 2 ghante<br>
• Original CNIC aur admit card zaroor layen<br><br>

<b>🔹 Qadam 5: Interview (Agar Shortlist Huye)</b><br>
• Sirf top performers ko interview ke liye bulaya jata hai<br>
• Sukkur IBA main campus mein panel interview hoga<br>
• Check karenge: Academic potential, motivation, financial need<br>
• Tamam original documents zaror layen<br><br>

<b>🔹 Qadam 6: Merit List Aur Admission</b><br>
• Final merit list website par post hogi<br>
• Selected students ko email/SMS se inform karenge<br>
• Admission formalities complete karen<br>
• Scholarship agreement par sign karen<br><br>

<b>📅 Zaroori Dates (Normal Cycle):</b><br>
• Applications Khulti Hain: June - July<br>
• Written Test: August<br>
• Interviews: September<br>
• Final Merit List: September<br>
• Classes Shuru: October (Fall semester)<br><br>

<b>📞 Madad Aur Sawalat:</b><br>
Admissions Office: 071-5644218, 071-5644276<br>
Email: admissions@iba-suk.edu.pk<br>
STHP Helpline: 071-5644000-05 ext. 1401''',
        'language': 'urdu'
    },
    
    # ==================== NATIONAL HONOURS PROGRAMME (NHP) / NTHP ====================
    {
        'question': 'What is NHP scholarship?',
        'answer': '''🏆 <b>National Honours Programme (NHP) / NTHP</b><br><br>
NHP (also called NTHP - National Talent Hunt Program) is a <b>merit-cum-need based scholarship program</b> at Sukkur IBA University designed to support exceptionally talented students from all over Pakistan.<br><br>

<b>🎯 Program Objectives:</b><br>
• Recognize and reward academic excellence<br>
• Provide opportunities to brilliant students regardless of financial background<br>
• Create future leaders and innovators<br>
• Promote national integration through education<br><br>

<b>💰 Scholarship Benefits:</b><br>
✅ <b>100% tuition fee waiver</b> for entire degree<br>
✅ Monthly living stipend: Rs. 8,000 - 12,000<br>
✅ Free textbooks and learning materials<br>
✅ Subsidized/free hostel accommodation<br>
✅ Laptop/tablet provided for studies<br>
✅ Priority internship and job placement assistance<br>
✅ International conference participation opportunities<br><br>

<b>📌 Eligibility Criteria:</b><br>
• Pakistani national with valid CNIC<br>
• Intermediate/FSc with minimum <b>80% marks</b> or A-Levels with A grades<br>
• Demonstrate financial need (family income below Rs. 100,000/month)<br>
• Age: 16-22 years at time of admission<br>
• Pass NHP entrance examination with high scores<br>
• Strong extracurricular activities and leadership qualities<br><br>

<b>📚 Available for All Programs:</b><br>
• BBA, MBA<br>
• BS/MS Computer Science<br>
• BS/MS Software Engineering<br>
• BS/BE Engineering (Electrical, Computer Systems)<br>
• BS Mathematics<br>
• BS Accounting & Finance<br>
• B.Ed (Education)<br>
• PhD programs<br><br>

<b>🎓 Selection Process:</b><br>
1. <b>Foundation Semester:</b> All applicants go through 6-month preparatory program<br>
   - Subjects: English, Mathematics, ICT<br>
   - Fee: Rs. 55,000 (one-time)<br>
   - Must secure minimum 2.2 GPA<br><br>
2. <b>Written Test:</b> Comprehensive exam covering multiple subjects<br>
3. <b>Interview:</b> Panel interview with faculty members<br>
4. <b>Merit Ranking:</b> Based on test score + interview + academic record<br>
5. <b>Scholarship Award:</b> Top performers get 100% NHP scholarship<br><br>

<b>📋 How to Maintain NHP Scholarship:</b><br>
• Maintain minimum 3.0 CGPA throughout degree<br>
• 85% attendance in all classes mandatory<br>
• Active participation in university activities<br>
• Annual performance review<br>
• No disciplinary violations<br><br>

<b>📅 Application Timeline:</b><br>
• Applications Open: May - June<br>
• Foundation Semester Test: July<br>
• Foundation Semester Starts: August<br>
• Regular Degree Programs: February (next year)<br><br>

<b>📞 NHP Contact:</b><br>
Phone: 071-5644000-05 ext. 1402<br>
Email: nhp@iba-suk.edu.pk<br>
Website: www.iba-suk.edu.pk/nhp''',
        'language': 'english'
    },
    {
        'question': 'NHP scholarship kya hai?',
        'answer': '''🏆 <b>National Honours Programme (NHP) / NTHP</b><br><br>
NHP (NTHP - National Talent Hunt Program bhi kehte hain) ek <b>merit-cum-need based scholarship program</b> hai Sukkur IBA University mein jo exceptional talented students ki madad karta hai poore Pakistan se.<br><br>

<b>🎯 Program Ke Maqasad:</b><br>
• Academic excellence ko recognize aur reward karna<br>
• Brilliant students ko financial background dekhe baghair opportunities dena<br>
• Future leaders aur innovators banana<br>
• Education ke zariye national integration promote karna<br><br>

<b>💰 Scholarship Ke Fayde:</b><br>
✅ <b>Poori degree ke liye 100% tuition fee waiver</b><br>
✅ Monthly living stipend: Rs. 8,000 - 12,000<br>
✅ Books aur learning materials bilkul free<br>
✅ Subsidized/free hostel accommodation<br>
✅ Studies ke liye laptop/tablet milta hai<br>
✅ Priority internship aur job placement assistance<br>
✅ International conferences mein jaane ka mauka<br><br>

<b>📌 Eligibility Criteria:</b><br>
• Pakistani national with valid CNIC<br>
• Intermediate/FSc mein minimum <b>80% marks</b> ya A-Levels mein A grades<br>
• Financial need demonstrate karna (family income Rs. 100,000/month se kam)<br>
• Umar: Admission ke waqt 16-22 saal<br>
• NHP entrance exam high scores ke saath pass karna<br>
• Strong extracurricular activities aur leadership qualities<br><br>

<b>📚 Tamam Programs Ke Liye Available:</b><br>
• BBA, MBA<br>
• BS/MS Computer Science<br>
• BS/MS Software Engineering<br>
• BS/BE Engineering (Electrical, Computer Systems)<br>
• BS Mathematics<br>
• BS Accounting & Finance<br>
• B.Ed (Education)<br>
• PhD programs<br><br>

<b>🎓 Selection Process:</b><br>
1. <b>Foundation Semester:</b> Sabhi applicants ko 6-month ki preparatory program se guzarna hota hai<br>
   - Subjects: English, Mathematics, ICT<br>
   - Fee: Rs. 55,000 (sirf ek baar)<br>
   - Minimum 2.2 GPA zaroori<br><br>
2. <b>Written Test:</b> Multiple subjects ka comprehensive exam<br>
3. <b>Interview:</b> Faculty members ke saath panel interview<br>
4. <b>Merit Ranking:</b> Test score + interview + academic record ke base par<br>
5. <b>Scholarship Award:</b> Top performers ko 100% NHP scholarship milti hai<br><br>

<b>📋 NHP Scholarship Kaise Maintain Karen:</b><br>
• Poori degree mein minimum 3.0 CGPA maintain karna zaroori<br>
• Tamam classes mein 85% attendance mandatory<br>
• University activities mein active participation<br>
• Har saal performance review hoga<br>
• Koi disciplinary violation nahi hona chahiye<br><br>

<b>📅 Application Timeline:</b><br>
• Applications Khulti Hain: May - June<br>
• Foundation Semester Test: July<br>
• Foundation Semester Shuru: August<br>
• Regular Degree Programs: February (aglay saal)<br><br>

<b>📞 NHP Contact:</b><br>
Phone: 071-5644000-05 ext. 1402<br>
Email: nhp@iba-suk.edu.pk<br>
Website: www.iba-suk.edu.pk/nhp''',
        'language': 'urdu'
    },
    {
        'question': 'What is NTHP?',
        'answer': '''🏆 <b>National Talent Hunt Program (NTHP)</b><br><br>
NTHP (also known as NHP - National Honours Programme) is Sukkur IBA University's flagship scholarship program for identifying and nurturing the brightest students across Pakistan.<br><br>

<b>Key Features:</b><br>
• 100% tuition fee waiver<br>
• Monthly stipend for living expenses<br>
• Free books and study materials<br>
• Hostel facilities provided<br>
• Laptop/technology support<br><br>

<b>Foundation Semester Component:</b><br>
NTHP students first complete a 6-month Foundation Semester to:<br>
• Build strong academic foundations<br>
• Assess student capabilities<br>
• Prepare for university-level coursework<br>
• Learn English, Mathematics, and ICT<br><br>

Top 100 performers in Foundation Semester qualify for:<br>
• Full 4-year bachelor's degree programs<br>
• 100% scholarship coverage<br>
• Additional academic and career support<br><br>

<b>Requirements:</b><br>
• Minimum 80% marks in Intermediate/FSc<br>
• Strong financial need<br>
• Pass entrance exam and interview<br>
• Maintain 3.0+ CGPA throughout<br><br>

<b>📞 Contact:</b><br>
Phone: 071-5644000-05<br>
Email: nhp@iba-suk.edu.pk<br><br>

For complete details, see "NHP scholarship" or visit www.iba-suk.edu.pk/nthp''',
        'language': 'english'
    },
    {
        'question': 'NTHP kya hai?',
        'answer': '''🏆 <b>National Talent Hunt Program (NTHP)</b><br><br>
NTHP (NHP - National Honours Programme bhi kehte hain) Sukkur IBA University ka flagship scholarship program hai jo poore Pakistan se sabse talented students ko identify aur nurture karta hai.<br><br>

<b>Khas Khasiyat:</b><br>
• 100% tuition fee waiver<br>
• Living expenses ke liye monthly stipend<br>
• Books aur study materials free<br>
• Hostel facilities milti hain<br>
• Laptop/technology support<br><br>

<b>Foundation Semester Component:</b><br>
NTHP students pehle 6-month ka Foundation Semester complete karte hain:<br>
• Academic foundations mazboot karne ke liye<br>
• Students ki capabilities assess karne ke liye<br>
• University-level coursework ke liye tayyari<br>
• English, Mathematics, aur ICT seekhte hain<br><br>

Foundation Semester mein top 100 performers qualify karte hain:<br>
• Poori 4-year bachelor's degree programs ke liye<br>
• 100% scholarship coverage<br>
• Additional academic aur career support<br><br>

<b>Zaroorat:</b><br>
• Intermediate/FSc mein minimum 80% marks<br>
• Strong financial need<br>
• Entrance exam aur interview pass karna<br>
• Poori degree mein 3.0+ CGPA maintain karna<br><br>

<b>📞 Rabta:</b><br>
Phone: 071-5644000-05<br>
Email: nhp@iba-suk.edu.pk<br><br>

Mukammal details ke liye "NHP scholarship" dekhen ya www.iba-suk.edu.pk/nthp par jayen''',
        'language': 'urdu'
    },
    
    # ==================== MERIT-BASED SCHOLARSHIPS ====================
    {
        'question': 'What are merit-based scholarships at Sukkur IBA?',
        'answer': '''🏅 <b>Merit-Based Scholarships at Sukkur IBA</b><br><br>
Sukkur IBA University offers generous merit scholarships to recognize and reward academic excellence.<br><br>

<b>💰 Scholarship Tiers:</b><br>
🥇 <b>Tier 1 (Top 5%):</b> 100% tuition fee waiver<br>
🥈 <b>Tier 2 (Top 10%):</b> 75% tuition fee waiver<br>
🥉 <b>Tier 3 (Top 20%):</b> 50% tuition fee waiver<br>
📊 <b>Tier 4 (Top 30%):</b> 25% tuition fee waiver<br><br>

<b>📌 How Merit is Calculated:</b><br>
• Entrance test score (NTS/SAT): 50%<br>
• Intermediate/FSc marks: 40%<br>
• Interview performance: 10%<br><br>

<b>✅ Eligibility:</b><br>
• Applicable to ALL undergraduate programs<br>
• Automatically considered based on admission merit<br>
• No separate application needed<br>
• Merit list determines scholarship tier<br><br>

<b>📋 How to Maintain Merit Scholarship:</b><br>
• Maintain minimum 3.0 CGPA (for 100% scholarship)<br>
• Maintain minimum 2.8 CGPA (for 75% scholarship)<br>
• Maintain minimum 2.5 CGPA (for 50% scholarship)<br>
• 80% attendance in all courses<br>
• Reviewed every semester<br><br>

<b>⚠️ Important Notes:</b><br>
• If CGPA drops, scholarship tier may reduce<br>
• Can be upgraded if performance improves<br>
• Cannot be combined with need-based scholarships<br>
• Applies to tuition fee only (not hostel/books)<br><br>

<b>💡 Pro Tips:</b><br>
• Prepare well for NTS/SAT entrance test<br>
• Strong intermediate marks increase chances<br>
• Consistently high GPA maintains scholarship<br>
• Participate in extracurricular activities<br><br>

<b>📞 Contact:</b><br>
Financial Aid Office: 071-5644000-05 ext. 1501<br>
Email: financialaid@iba-suk.edu.pk''',
        'language': 'english'
    },
    {
        'question': 'Sukkur IBA mein merit scholarships kya hain?',
        'answer': '''🏅 <b>Sukkur IBA Mein Merit-Based Scholarships</b><br><br>
Sukkur IBA University academic excellence ko recognize aur reward karne ke liye kaafi generous merit scholarships deti hai.<br><br>

<b>💰 Scholarship Tiers:</b><br>
🥇 <b>Tier 1 (Top 5%):</b> 100% tuition fee waiver<br>
🥈 <b>Tier 2 (Top 10%):</b> 75% tuition fee waiver<br>
🥉 <b>Tier 3 (Top 20%):</b> 50% tuition fee waiver<br>
📊 <b>Tier 4 (Top 30%):</b> 25% tuition fee waiver<br><br>

<b>📌 Merit Kaise Calculate Hoti Hai:</b><br>
• Entrance test score (NTS/SAT): 50%<br>
• Intermediate/FSc marks: 40%<br>
• Interview performance: 10%<br><br>

<b>✅ Eligibility:</b><br>
• Sab undergraduate programs ke liye applicable<br>
• Admission merit ke base par automatically consider hote hain<br>
• Alag se application ki zaroorat nahi<br>
• Merit list se scholarship tier decide hoti hai<br><br>

<b>📋 Merit Scholarship Kaise Maintain Karen:</b><br>
• Minimum 3.0 CGPA maintain karen (100% scholarship ke liye)<br>
• Minimum 2.8 CGPA maintain karen (75% scholarship ke liye)<br>
• Minimum 2.5 CGPA maintain karen (50% scholarship ke liye)<br>
• Tamam courses mein 80% attendance<br>
• Har semester review hoti hai<br><br>

<b>⚠️ Zaroori Batein:</b><br>
• Agar CGPA gir gai, scholarship tier kam ho sakti hai<br>
• Performance improve hone par upgrade bhi ho sakti hai<br>
• Need-based scholarships ke saath combine nahi ho sakti<br>
• Sirf tuition fee ke liye apply hoti hai (hostel/books nahi)<br><br>

<b>💡 Khas Tips:</b><br>
• NTS/SAT entrance test ke liye achhi tayyari karen<br>
• Strong intermediate marks se chances barh jate hain<br>
• Consistently high GPA se scholarship maintain hoti hai<br>
• Extracurricular activities mein participate karen<br><br>

<b>📞 Rabta:</b><br>
Financial Aid Office: 071-5644000-05 ext. 1501<br>
Email: financialaid@iba-suk.edu.pk''',
        'language': 'urdu'
    },
    
    # ==================== NEED-BASED SCHOLARSHIPS ====================
    {
        'question': 'What are need-based scholarships?',
        'answer': '''💙 <b>Need-Based Financial Aid at Sukkur IBA</b><br><br>
Sukkur IBA University provides need-based scholarships to ensure that financial constraints don't prevent talented students from getting quality education.<br><br>

<b>💰 Coverage Levels:</b><br>
• <b>100% scholarship:</b> Full tuition fee waiver<br>
• <b>75% scholarship:</b> Partial tuition coverage<br>
• <b>50% scholarship:</b> Half tuition covered<br>
• <b>25% scholarship:</b> Quarter tuition assistance<br><br>

<b>📌 Eligibility Criteria:</b><br>
✅ Pakistani national studying at Sukkur IBA<br>
✅ Family income below Rs. 60,000/month<br>
✅ Demonstrated financial hardship<br>
✅ Minimum 2.5 CGPA (for continuing students)<br>
✅ Good character and discipline record<br><br>

<b>📋 Required Documents:</b><br>
• Income certificate from Assistant Commissioner<br>
• Salary slips or business income proof<br>
• CNIC copies (parents and student)<br>
• Utility bills (electricity, gas, water)<br>
• Property/tax documents (if applicable)<br>
• Bank statements (last 3 months)<br>
• Brothers/sisters education status<br>
• Medical expenses (if any family member is ill)<br><br>

<b>📅 Application Process:</b><br>
1. Download form from www.iba-suk.edu.pk/financial-aid<br>
2. Fill complete application with all details<br>
3. Attach all required documents (certified copies)<br>
4. Submit to Financial Aid Office<br>
5. Committee reviews and verifies documents<br>
6. Home visit may be conducted for verification<br>
7. Scholarship decision communicated within 4-6 weeks<br><br>

<b>🔄 Renewal Requirements:</b><br>
• Re-apply every year<br>
• Maintain minimum 2.5 CGPA<br>
• 75% attendance mandatory<br>
• No disciplinary actions<br>
• Update financial documents annually<br><br>

<b>💡 Additional Support Available:</b><br>
• Interest-free payment installments<br>
• Work-study programs<br>
• Emergency financial assistance<br>
• Book bank facility (free textbook lending)<br><br>

<b>⚠️ Important Notes:</b><br>
• Cannot combine with merit scholarship (whichever is higher applies)<br>
• Applies to tuition fee only<br>
• Limited slots available - apply early<br>
• False information leads to scholarship cancellation<br><br>

<b>📞 Contact Financial Aid Office:</b><br>
Phone: 071-5644000-05 ext. 1501<br>
Email: financialaid@iba-suk.edu.pk<br>
Office Hours: Monday-Friday, 9:00 AM - 5:00 PM''',
        'language': 'english'
    },
    {
        'question': 'Need-based scholarship kya hai?',
        'answer': '''💙 <b>Sukkur IBA Mein Need-Based Financial Aid</b><br><br>
Sukkur IBA University need-based scholarships deti hai taake financial problems ki wajah se talented students ko quality education se mehroom na hona pare.<br><br>

<b>💰 Coverage Levels:</b><br>
• <b>100% scholarship:</b> Poori tuition fee waiver<br>
• <b>75% scholarship:</b> Kuch hissa tuition ka cover hota hai<br>
• <b>50% scholarship:</b> Aadhi tuition cover hoti hai<br>
• <b>25% scholarship:</b> Quarter tuition ki madad<br><br>

<b>📌 Eligibility Criteria:</b><br>
✅ Pakistani national jo Sukkur IBA mein parh rahe hain<br>
✅ Family income Rs. 60,000/month se kam<br>
✅ Financial hardship demonstrate karni hogi<br>
✅ Minimum 2.5 CGPA (continuing students ke liye)<br>
✅ Achha character aur discipline record<br><br>

<b>📋 Zaroori Documents:</b><br>
• Assistant Commissioner se income certificate<br>
• Salary slips ya business income proof<br>
• CNIC copies (parents aur student ke)<br>
• Utility bills (bijli, gas, paani)<br>
• Property/tax documents (agar applicable ho)<br>
• Bank statements (last 3 mahine ke)<br>
• Bhai/behen ki education status<br>
• Medical expenses (agar koi bimar ho)<br><br>

<b>📅 Application Process:</b><br>
1. www.iba-suk.edu.pk/financial-aid se form download karen<br>
2. Mukammal application form bharen<br>
3. Tamam zaroori documents attach karen (certified copies)<br>
4. Financial Aid Office mein submit karen<br>
5. Committee review aur verify karegi<br>
6. Verification ke liye ghar par visit ho sakti hai<br>
7. 4-6 hafte mein scholarship decision bata diya jata hai<br><br>

<b>🔄 Renewal Requirements:</b><br>
• Har saal dobara apply karna hoga<br>
• Minimum 2.5 CGPA maintain karni hogi<br>
• 75% attendance zaroori<br>
• Koi disciplinary action nahi hona chahiye<br>
• Har saal financial documents update karni hongi<br><br>

<b>💡 Additional Support Bhi Milti Hai:</b><br>
• Interest-free payment installments<br>
• Work-study programs<br>
• Emergency financial assistance<br>
• Book bank facility (free textbook lending)<br><br>

<b>⚠️ Zaroori Batein:</b><br>
• Merit scholarship ke saath combine nahi ho sakti (jo zyada ho woh apply hoga)<br>
• Sirf tuition fee ke liye apply hoti hai<br>
• Limited seats hain - jaldi apply karen<br>
• Jhooti information se scholarship cancel ho jati hai<br><br>

<b>📞 Financial Aid Office Se Rabta:</b><br>
Phone: 071-5644000-05 ext. 1501<br>
Email: financialaid@iba-suk.edu.pk<br>
Office Hours: Monday-Friday, 9:00 AM - 5:00 PM''',
        'language': 'urdu'
    },
    
    # ==================== EXTERNAL SCHOLARSHIPS ====================
    {
        'question': 'What external scholarships are available?',
        'answer': '''🌍 <b>External Scholarship Partnerships at Sukkur IBA</b><br><br>
Sukkur IBA University has partnerships with various organizations offering scholarships to students:<br><br>

<b>🏦 1. United Bank Limited (UBL) Excellence Scholarship</b><br>
• Full tuition fee coverage<br>
• Available for BBA and MBA students<br>
• Merit-based (minimum 3.5 CGPA)<br>
• Provides laptop and monthly stipend<br>
• Apply through UBL Foundation website<br><br>

<b>🇺🇸 2. USAID Merit & Need-Based Scholarship</b><br>
• Covers tuition + living expenses<br>
• For undergraduate and graduate students<br>
• Focus on economically disadvantaged students<br>
• Requires community service commitment<br>
• Apply: www.usaidscholarship.org<br><br>

<b>📚 3. Higher Education Commission (HEC) Scholarships</b><br>
• Need-Based Undergraduate Scholarship<br>
• Indigenous PhD Scholarship<br>
• International Research Support Initiative (IRSIP)<br>
• Apply through HEC portal: https://hec.gov.pk/scholarships<br><br>

<b>🍪 4. Continental Biscuits Limited Scholarship</b><br>
• For business and engineering students<br>
• Partial tuition coverage (50%)<br>
• Internship opportunities at Continental<br>
• Apply through Sukkur IBA Career Services<br><br>

<b>🏅 5. Short Term Scholarship (STS) Program</b><br>
• For summer courses and workshops<br>
• Covers course fee and materials<br>
• Merit-based selection<br>
• Apply during summer semester announcements<br><br>

<b>⚽ 6. Sports Scholarship</b><br>
• For national/provincial level athletes<br>
• Up to 50% tuition fee waiver<br>
• Must represent university in competitions<br>
• Contact Sports Department: sports@iba-suk.edu.pk<br><br>

<b>🎭 7. Cultural & Arts Scholarship</b><br>
• For students with exceptional talent in music, drama, art<br>
• 25-50% tuition waiver<br>
• Active participation in university cultural events required<br>
• Contact Student Affairs: studentaffairs@iba-suk.edu.pk<br><br>

<b>📋 How to Apply for External Scholarships:</b><br>
1. Visit Career Services Office (CSO) at Sukkur IBA<br>
2. Check eligibility criteria for each scholarship<br>
3. Prepare required documents<br>
4. Submit applications before deadlines<br>
5. University will endorse/recommend strong candidates<br><br>

<b>💡 Pro Tip:</b> Keep checking notice boards and university website for new scholarship announcements!<br><br>

<b>📞 For Guidance:</b><br>
Career Services Office: 071-5644000-05 ext. 1601<br>
Email: cso@iba-suk.edu.pk''',
        'language': 'english'
    },
    {
        'question': 'Konsi external scholarships available hain?',
        'answer': '''🌍 <b>Sukkur IBA Mein External Scholarship Partnerships</b><br><br>
Sukkur IBA University ki mukhtalif organizations ke saath partnerships hain jo students ko scholarships deti hain:<br><br>

<b>🏦 1. United Bank Limited (UBL) Excellence Scholarship</b><br>
• Poori tuition fee cover hoti hai<br>
• BBA aur MBA students ke liye available<br>
• Merit-based (minimum 3.5 CGPA)<br>
• Laptop aur monthly stipend milta hai<br>
• UBL Foundation website se apply karen<br><br>

<b>🇺🇸 2. USAID Merit & Need-Based Scholarship</b><br>
• Tuition + living expenses cover hoti hain<br>
• Undergraduate aur graduate students ke liye<br>
• Economically disadvantaged students par focus<br>
• Community service commitment zaroori<br>
• Apply: www.usaidscholarship.org<br><br>

<b>📚 3. Higher Education Commission (HEC) Scholarships</b><br>
• Need-Based Undergraduate Scholarship<br>
• Indigenous PhD Scholarship<br>
• International Research Support Initiative (IRSIP)<br>
• HEC portal se apply karen: https://hec.gov.pk/scholarships<br><br>

<b>🍪 4. Continental Biscuits Limited Scholarship</b><br>
• Business aur engineering students ke liye<br>
• Partial tuition coverage (50%)<br>
• Continental mein internship opportunities<br>
• Sukkur IBA Career Services se apply karen<br><br>

<b>🏅 5. Short Term Scholarship (STS) Program</b><br>
• Summer courses aur workshops ke liye<br>
• Course fee aur materials cover hoti hain<br>
• Merit-based selection<br>
• Summer semester announcements ke waqt apply karen<br><br>

<b>⚽ 6. Sports Scholarship</b><br>
• National/provincial level athletes ke liye<br>
• 50% tak tuition fee waiver<br>
• University ko competitions mein represent karna hoga<br>
• Sports Department se rabta: sports@iba-suk.edu.pk<br><br>

<b>🎭 7. Cultural & Arts Scholarship</b><br>
• Music, drama, art mein exceptional talent wale students ke liye<br>
• 25-50% tuition waiver<br>
• University cultural events mein active participation zaroori<br>
• Student Affairs se rabta: studentaffairs@iba-suk.edu.pk<br><br>

<b>📋 External Scholarships Ke Liye Kaise Apply Karen:</b><br>
1. Sukkur IBA ke Career Services Office (CSO) par jayen<br>
2. Har scholarship ki eligibility criteria check karen<br>
3. Zaroori documents tayyar karen<br>
4. Deadlines se pehle applications submit karen<br>
5. University strong candidates ko endorse/recommend karegi<br><br>

<b>💡 Khas Tip:</b> Notice boards aur university website regularly check karte rahen nayi scholarships ke liye!<br><br>

<b>📞 Guidance Ke Liye:</b><br>
Career Services Office: 071-5644000-05 ext. 1601<br>
Email: cso@iba-suk.edu.pk''',
        'language': 'urdu'
    },
    
    # ==================== GENERAL SCHOLARSHIP QUERIES ====================
    {
        'question': 'Are scholarships available?',
        'answer': '''💰 <b>Yes! Comprehensive Scholarship Opportunities at Sukkur IBA</b><br><br>

<b>🎓 University Scholarships:</b><br>
✅ <b>Merit-Based:</b> 25% to 100% tuition waiver based on academic performance<br>
✅ <b>Need-Based:</b> Financial aid for economically disadvantaged students<br>
✅ <b>STHP:</b> Sindh Talent Hunt Program (100% scholarship)<br>
✅ <b>NHP/NTHP:</b> National Honours Programme (100% scholarship + stipend)<br><br>

<b>🌍 External Partnerships:</b><br>
✅ UBL Excellence Scholarship<br>
✅ USAID Merit & Need-Based<br>
✅ HEC Scholarships<br>
✅ Continental Biscuits Scholarship<br>
✅ Short Term Scholarship (STS)<br><br>

<b>🏅 Special Scholarships:</b><br>
✅ Sports Scholarship (for athletes)<br>
✅ Cultural & Arts Scholarship<br>
✅ Work-Study Programs<br><br>

<b>📌 Coverage:</b><br>
• Tuition fee waivers (partial to full)<br>
• Monthly stipends (for some programs)<br>
• Free books and materials<br>
• Hostel subsidies<br>
• Laptop/technology support<br><br>

<b>💡 Application Tips:</b><br>
• Strong academic record increases chances<br>
• Apply early - limited slots<br>
• Maintain good CGPA to keep scholarship<br>
• Check Financial Aid Office for all opportunities<br><br>

<b>📞 Get Detailed Information:</b><br>
Financial Aid: 071-5644000-05 ext. 1501<br>
Email: financialaid@iba-suk.edu.pk<br><br>

<i>Ask about specific scholarships like "STHP", "NHP", "merit scholarship", or "need-based scholarship" for detailed information!</i>''',
        'language': 'english'
    },
    {
        'question': 'Scholarships milti hain?',
        'answer': '''💰 <b>Haan! Sukkur IBA Mein Bahut Sari Scholarship Opportunities Hain</b><br><br>

<b>🎓 University Scholarships:</b><br>
✅ <b>Merit-Based:</b> Academic performance ke base par 25% se 100% tak tuition waiver<br>
✅ <b>Need-Based:</b> Economically disadvantaged students ke liye financial aid<br>
✅ <b>STHP:</b> Sindh Talent Hunt Program (100% scholarship)<br>
✅ <b>NHP/NTHP:</b> National Honours Programme (100% scholarship + stipend)<br><br>

<b>🌍 External Partnerships:</b><br>
✅ UBL Excellence Scholarship<br>
✅ USAID Merit & Need-Based<br>
✅ HEC Scholarships<br>
✅ Continental Biscuits Scholarship<br>
✅ Short Term Scholarship (STS)<br><br>

<b>🏅 Khas Scholarships:</b><br>
✅ Sports Scholarship (athletes ke liye)<br>
✅ Cultural & Arts Scholarship<br>
✅ Work-Study Programs<br><br>

<b>📌 Coverage:</b><br>
• Tuition fee waivers (partial se full tak)<br>
• Monthly stipends (kuch programs mein)<br>
• Free books aur materials<br>
• Hostel subsidies<br>
• Laptop/technology support<br><br>

<b>💡 Application Tips:</b><br>
• Strong academic record se chances barh jate hain<br>
• Jaldi apply karen - limited slots hain<br>
• Scholarship maintain karne ke liye achhi CGPA rakhen<br>
• Financial Aid Office se tamam opportunities check karen<br><br>

<b>📞 Mukammal Maloomat Ke Liye:</b><br>
Financial Aid: 071-5644000-05 ext. 1501<br>
Email: financialaid@iba-suk.edu.pk<br><br>

<i>Specific scholarships ke baare mein poochen jaise "STHP", "NHP", "merit scholarship", ya "need-based scholarship" detailed information ke liye!</i>''',
        'language': 'urdu'
    },
]

# Convert to DataFrame
new_df = pd.DataFrame(scholarship_data)

# Append to existing dataset
combined_df = pd.concat([df, new_df], ignore_index=True)

# Remove any duplicate questions
combined_df = combined_df.drop_duplicates(subset=['question', 'language'], keep='last')

# Save updated dataset
combined_df.to_csv('data/Chatbot_Dataset_bilingual.csv', index=False, encoding='utf-8-sig')

print(f"\n✅ SUCCESS!")
print(f"📊 Previous dataset: {len(df)} rows")
print(f"📊 Added scholarship data: {len(new_df)} rows")
print(f"📊 Updated dataset: {len(combined_df)} rows")
print(f"\n🎓 Scholarship Information Added:")
print("   • Sindh Talent Hunt Program (STHP)")
print("   • National Honours Programme (NHP/NTHP)")
print("   • Merit-Based Scholarships")
print("   • Need-Based Scholarships")
print("   • External Scholarships (UBL, USAID, HEC, etc.)")
print("   • Sports & Cultural Scholarships")
print("\n✅ Both English and Urdu versions included!")
print(f"💾 Backup saved: {backup_file}")
