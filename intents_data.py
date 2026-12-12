INTENTS = {
    # New Students (8)
    "admission": {"role": "new", "keywords": ["admission", "apply", "score", "accept", "join"], "response": "Admission requires high school meeting the faculty minimum score."},
    "documents": {"role": "new", "keywords": ["documents", "papers", "birth", "photos", "submit"], "response": "Submit high school certificate, birth certificate, ID copy, and 6 photos."},
    "tuition": {"role": "new", "keywords": ["tuition", "fees", "cost", "pay", "scholarship"], "response": "Fees vary by faculty. Up to 50% merit scholarships are available."},
    "majors": {"role": "new", "keywords": ["majors", "faculties", "departments", "programs", "study"], "response": "Programs: Engineering, Computer Science, Business, Pharmacy, and Dentistry."},
    "placement": {"role": "new", "keywords": ["placement", "english", "level", "assessment"], "response": "All new students take an English Placement Test before registration."},
    "housing": {"role": "new", "keywords": ["housing", "dorm", "bus", "transportation", "route"], "response": "On-campus dorms and university bus routes are available."},
    "calendar": {"role": "new", "keywords": ["start", "begin", "fall", "spring", "deadline"], "response": "Fall starts late September; Spring starts mid-February."},
    "transfer": {"role": "new", "keywords": ["transfer", "another", "equivalent", "credit"], "response": "Submit an official transcript and course syllabi for credit transfer."},

    # Current Students (11)
    "registration": {"role": "current", "keywords": ["register", "registration", "courses", "advisor", "hours"], "response": "Register via Student Portal after advisor approval (12-18 credit hours)."},
    "add_drop": {"role": "current", "keywords": ["add", "drop", "change", "modify", "swap"], "response": "Add/Drop runs during the first two weeks without penalty."},
    "withdraw": {"role": "current", "keywords": ["withdraw", "withdrawal", "w", "cancel"], "response": "Withdraw up to Week 10 with a 'W' grade (non-refundable)."},
    "prereq": {"role": "current", "keywords": ["prerequisite", "prereq", "before", "unlock"], "response": "You must pass the prerequisite course before registering the next one."},
    "exams": {"role": "current", "keywords": ["exam", "midterm", "final", "timetable", "hall"], "response": "Midterms are in Week 7-8; Finals in Week 15-16. Check halls on portal."},
    "appeal": {"role": "current", "keywords": ["grade", "appeal", "recheck", "remark", "dispute"], "response": "Submit grade appeals on the portal within 5 working days of results."},
    "gpa": {"role": "current", "keywords": ["gpa", "cgpa", "probation", "warning", "average"], "response": "GPA is out of 4.0. Below 2.0 triggers academic probation (max 12 hrs)."},
    "attendance": {"role": "current", "keywords": ["attendance", "absent", "sick", "medical", "excuse"], "response": "Minimum attendance is 75%. Submit medical excuses within 48 hours."},
    "internship": {"role": "current", "keywords": ["internship", "training", "summer", "field"], "response": "Summer internship is mandatory after completing 70 credit hours."},
    "lost_id": {"role": "current", "keywords": ["lost", "id", "card", "replacement", "missing"], "response": "Report lost ID to Security, pay fee at Finance, and visit Student Affairs."},
    "facilities": {"role": "current", "keywords": ["wifi", "internet", "library", "cafeteria", "clinic"], "response": "Wi-Fi uses your university email. Library is open 8 AM - 6 PM."},

    # Graduates (5)
    "clearance": {"role": "graduate", "keywords": ["clearance", "clear", "form", "finish"], "response": "Complete digital clearance from Library, Labs, Finance, and Student Affairs."},
    "grad_cert": {"role": "graduate", "keywords": ["graduation", "certificate", "degree", "diploma"], "response": "Temporary certificates take 2 weeks; original certificates take 3 months."},
    "transcript": {"role":"graduate", "keywords": ["transcript", "grades", "record", "sealed"], "response": "Official sealed transcripts are issued by the Registrar in 3 working days."},
    "postgrad": {"role": "graduate", "keywords": ["master", "masters", "phd", "postgraduate"], "response": "Alumni get a 15% discount on Master's and Postgraduate programs."},
    "career": {"role": "graduate", "keywords": ["job", "career", "cv", "resume", "fair", "alumni"], "response": "The Career Center offers CV reviews and hosts the Annual Job Fair."},

    # General (6)
    "greeting": {"role": "all", "keywords": ["hello", "hi", "hey", "morning", "evening"], "response": "Hello! Welcome to the University Help Desk. How can I help?"},
    "goodbye": {"role": "all", "keywords": ["bye", "goodbye", "exit", "quit", "done"], "response": "Goodbye! Best of luck with your studies."},
    "thanks": {"role": "all", "keywords": ["thank", "thanks", "appreciate", "great"], "response": "You're welcome! Let me know if you need anything else."},
    "help": {"role": "all", "keywords": ["help", "topics", "options", "assist", "guide"], "response": "Ask me about Admissions, Registration, Exams, GPA, or Graduation."},
    "office": {"role": "all", "keywords": ["office", "hours", "where", "location", "contact"], "response": "Student Affairs is in Building A, Ground Floor (Sun-Thu, 9 AM - 3 PM)."},
    "switch_role": {"role": "all", "keywords": ["switch", "role", "status", "profile"], "response": "Type 'role new', 'role current', or 'role graduate' to switch status."}
}

FALLBACK = "Sorry, I didn't understand. Ask about admissions, registration, exams, GPA, or graduation."
