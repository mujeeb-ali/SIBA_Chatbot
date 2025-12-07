import pandas as pd

csv_path = 'data/Chatbot_Dataset_bilingual.csv'
df = pd.read_csv(csv_path)
print(f"Current total: {len(df)}")

# Add specific fee structure questions for each program
specific_questions = [
    # CS/Computer Science specific
    {'question': 'What is the fee structure of CS computer science in IBA?', 'answer': '💻 <b>BS Computer Science Fee Structure at Sukkur IBA:</b><br><br><b>Per Semester Fee:</b><br>• Tuition Fee: Rs. 98,000<br>• Lab Fee: Rs. 8,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total per semester: Rs. 109,000</b><br><br><b>One-Time Charges:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000 (refundable)<br><br><b>Annual Cost:</b><br>• 2 semesters: Rs. 218,000<br>• 4-year total: Rs. 872,000 (approx)<br><br><b>💡 Scholarships Available:</b><br>Merit-based & Need-based scholarships can cover 25-100% of tuition fee.<br><br><b>📞 Contact:</b> 071-5644000-05 ext. 1524<br><b>📧 Email:</b> finance@iba-suk.edu.pk', 'language': 'english'},
    {'question': 'CS computer science ki fees kitni hai IBA mein?', 'answer': '💻 <b>Sukkur IBA Mein BS Computer Science Ki Fees:</b><br><br><b>Har Semester Ki Fee:</b><br>• Tuition Fee: Rs. 98,000<br>• Lab Fee: Rs. 8,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total har semester: Rs. 109,000</b><br><br><b>Ek Dafa Charges:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000 (wapas milta hai)<br><br><b>Saalana Kharcha:</b><br>• 2 semesters: Rs. 218,000<br>• 4 saal total: Rs. 872,000 (approx)<br><br><b>💡 Scholarships:</b><br>Merit aur need-based scholarships se 25-100% tak fee maafi mil sakti hai.<br><br><b>📞 Rabta:</b> 071-5644000-05 ext. 1524<br><b>📧 Email:</b> finance@iba-suk.edu.pk', 'language': 'urdu'},
    
    # Software Engineering specific
    {'question': 'What is the fee structure for Software Engineering?', 'answer': '💻 <b>BS Software Engineering Fee Structure at Sukkur IBA:</b><br><br><b>Per Semester Fee:</b><br>• Tuition Fee: Rs. 98,000<br>• Lab Fee: Rs. 8,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total per semester: Rs. 109,000</b><br><br><b>One-Time Charges:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000 (refundable)<br><br><b>Annual Cost:</b><br>• 2 semesters: Rs. 218,000<br>• 4-year total: Rs. 872,000 (approx)<br><br><b>💡 Note:</b> Same as Computer Science program<br><br><b>📞 Contact:</b> 071-5644000-05 ext. 1524', 'language': 'english'},
    {'question': 'Software Engineering ki fee kitni hai?', 'answer': '💻 <b>BS Software Engineering Ki Fees Sukkur IBA Mein:</b><br><br><b>Har Semester Ki Fee:</b><br>• Tuition Fee: Rs. 98,000<br>• Lab Fee: Rs. 8,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total har semester: Rs. 109,000</b><br><br><b>Ek Dafa Charges:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000 (wapas milta hai)<br><br><b>Saalana:</b><br>• 2 semesters: Rs. 218,000<br>• 4 saal: Rs. 872,000 (approx)<br><br><b>📞 Rabta:</b> 071-5644000-05 ext. 1524', 'language': 'urdu'},
    
    # Electrical Engineering specific
    {'question': 'What is the fee structure for Electrical Engineering?', 'answer': '⚡ <b>BS Electrical Engineering Fee Structure at Sukkur IBA:</b><br><br><b>Per Semester Fee:</b><br>• Tuition Fee: Rs. 95,000<br>• Lab Fee: Rs. 7,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total per semester: Rs. 105,000</b><br><br><b>One-Time Charges:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000 (refundable)<br><br><b>Annual Cost:</b><br>• 2 semesters: Rs. 210,000<br>• 4-year total: Rs. 840,000 (approx)<br><br><b>📞 Contact:</b> 071-5644000-05 ext. 1524', 'language': 'english'},
    {'question': 'Electrical Engineering ki fees kitni hai?', 'answer': '⚡ <b>BS Electrical Engineering Ki Fees:</b><br><br><b>Har Semester:</b><br>• Tuition Fee: Rs. 95,000<br>• Lab Fee: Rs. 7,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total: Rs. 105,000</b><br><br><b>Ek Dafa:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000<br><br><b>Saalana:</b><br>• Rs. 210,000<br>• 4 saal: Rs. 840,000<br><br><b>📞 Rabta:</b> 071-5644000-05 ext. 1524', 'language': 'urdu'},
    
    # BBA specific
    {'question': 'What is the fee structure for BBA?', 'answer': '💼 <b>BBA Fee Structure at Sukkur IBA:</b><br><br><b>Per Semester Fee:</b><br>• Tuition Fee: Rs. 72,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total per semester: Rs. 75,000</b><br><br><b>One-Time Charges:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000 (refundable)<br><br><b>Annual Cost:</b><br>• 2 semesters: Rs. 150,000<br>• 4-year total: Rs. 600,000 (approx)<br><br><b>💡 Specializations:</b> Finance, Marketing, HR, Supply Chain<br><br><b>📞 Contact:</b> 071-5644000-05 ext. 1524', 'language': 'english'},
    {'question': 'BBA ki fee structure kya hai?', 'answer': '💼 <b>BBA Ki Fees Sukkur IBA Mein:</b><br><br><b>Har Semester:</b><br>• Tuition Fee: Rs. 72,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total: Rs. 75,000</b><br><br><b>Ek Dafa:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000<br><br><b>Saalana:</b><br>• Rs. 150,000<br>• 4 saal: Rs. 600,000<br><br><b>📞 Rabta:</b> 071-5644000-05 ext. 1524', 'language': 'urdu'},
    
    # MBA specific
    {'question': 'What is the MBA fee structure?', 'answer': '🎓 <b>MBA Fee Structure at Sukkur IBA:</b><br><br><b>Per Semester Fee:</b><br>• Tuition Fee: Rs. 82,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total per semester: Rs. 85,000</b><br><br><b>One-Time Charges:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000 (refundable)<br><br><b>Total Program Cost:</b><br>• 4 semesters (2 years): Rs. 340,000<br><br><b>💡 Evening & Weekend classes available</b><br><br><b>📞 Contact:</b> 071-5644000-05 ext. 1524', 'language': 'english'},
    {'question': 'MBA ki fees kitni hai?', 'answer': '🎓 <b>MBA Ki Fees Sukkur IBA Mein:</b><br><br><b>Har Semester:</b><br>• Tuition Fee: Rs. 82,000<br>• Library Fee: Rs. 2,000<br>• Sports Fee: Rs. 1,000<br>• <b>Total: Rs. 85,000</b><br><br><b>Ek Dafa:</b><br>• Admission Fee: Rs. 5,000<br>• Security Deposit: Rs. 10,000<br><br><b>Pura Program:</b><br>• 4 semesters (2 saal): Rs. 340,000<br><br><b>💡 Sham aur weekend classes hain</b><br><br><b>📞 Rabta:</b> 071-5644000-05 ext. 1524', 'language': 'urdu'},
]

print(f"Adding {len(specific_questions)} specific fee questions...")

# Add to CSV
new_df = pd.DataFrame(specific_questions)
df = pd.concat([df, new_df], ignore_index=True)
df.to_csv(csv_path, index=False, encoding='utf-8')

print(f"Total questions now: {len(df)}")
print("Specific program fee questions added successfully!")
