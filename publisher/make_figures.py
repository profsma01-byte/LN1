"""Generate all 100 textbook figures into publisher/figures/Figure_X_Y.png"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import figlib as F

BASE = os.path.dirname(os.path.abspath(__file__))
F.init_fonts(os.path.join(BASE, "fonts"))
OUT = os.path.join(BASE, "figures")
os.makedirs(OUT, exist_ok=True)

def P(fid): return os.path.join(OUT, "Figure_" + fid.replace(".", "_") + ".png")

# kind, args, kwargs  (labels are the diagram node labels)
SPECS = {
"1.1": ("triangle", (["Client", "Counsellor", "Social & cultural context"], "Collaborative relationship")),
"1.2": ("flow_h", (["Universal prevention\nwhole population", "Selective prevention\nat-risk groups", "Indicated prevention\nearly signs present"],), {}),
"1.3": ("venn3", (["Biological", "Psychological", "Social"], "Human functioning")),
"2.1": ("flow_h", (["1  Understanding self\ntraits & abilities", "2  Knowledge of occupations\nrequirements & prospects", "3  True reasoning\nrelating self to work"],), {}),
"2.2": ("flow_h", (["Before conditioning\nTone → no response\nFood → salivation", "Pairing\nTone + Food\n→ salivation", "After conditioning\nTone → salivation\n(learned response)"],), {}),
"2.3": ("triangle", (["Congruence", "Unconditional positive regard", "Empathic understanding"], "Person-centred\ntherapist attitudes")),
"2.4": ("flow_h", (["A  Activating event", "B  Belief about the event", "C  Consequence", "D  Disputation", "E  Effective new belief"],), {}),
"2.5": ("timeline", (["1909\nParsons: Choosing\na Vocation", "1946\nAPA counselling\ngroup founded", "1951\nRogers: Client-\nCentered Therapy", "1963\nCommunity mental\nhealth movement", "1992\nMulticultural\ncompetencies", "2000s–today\nEvidence-based\n& digital practice"],), {}),
"3.1": ("hub", (["Knowledge", "Professional skills", "Values", "Ethics", "Reflective practice", "Professional belonging"], "Professional identity")),
"3.2": ("cycle", (["Assess", "Plan", "Intervene", "Evaluate", "Reflect"], "Professional\npractice cycle")),
"3.3": ("flow_h", (["Identify the dilemma", "Gather information & principles", "Consider alternatives", "Consult appropriately", "Decide on a course", "Document & review"],), {}),
"4.1": ("nervous", (), {}),
"4.2": ("cycle", (["Task demand", "Anticipates discomfort", "Avoidance", "Immediate relief", "Longer-term costs"], "Negative\nreinforcement")),
"4.3": ("hub", (["Autonomy", "Competence", "Relatedness"], "Basic psychological\nneeds (SDT)")),
"4.4": ("hub", (["Biological", "Cognitive", "Emotional", "Behavioural", "Social", "Developmental"], "Human functioning")),
"5.1": ("hub", (["Physical", "Cognitive", "Emotional", "Social"], "Lifespan\ndevelopment")),
"5.2": ("zpd", (), {}),
"5.3": ("concentric", (["Microsystem", "Mesosystem", "Exosystem", "Macrosystem", "Chronosystem (time)"], "Individual: child"), {"note": "Development occurs within nested systems, changing over time."}),
"5.4": ("timeline", (["Infancy\nAttachment & senses", "Early childhood\nLanguage & play", "Middle childhood\nSchool & peers", "Adolescence\nIdentity & autonomy", "Adulthood\nWork & relationships", "Later life\nReview & adaptation"],), {}),
"6.1": ("hub", (["Psychodynamic", "Humanistic", "Cognitive-behavioural", "Systemic", "Multicultural", "Integrative"], "Counselling psychology\ntheoretical families")),
"6.2": ("flow_h", (["Antecedent\nwhat happens before", "Behaviour\nthe action or response", "Consequence\nwhat follows"],), {}),
"6.3": ("cycle", (["Thoughts", "Feelings", "Physical sensations", "Behaviours"], "Cognitive-behavioural\nmodel")),
"6.4": ("cycle", (["Individual behaviour", "Interaction patterns", "Family beliefs & rules", "Relationships"], "Family system")),
"6.5": ("hub", (["Mindfulness", "Distress tolerance", "Emotion regulation", "Interpersonal effectiveness"], "DBT skills")),
"6.6": ("hub", (["Client needs & preferences", "Research evidence", "Culture & context", "Counsellor competence", "Risk & suitability", "Therapeutic fit"], "Selecting a counselling\approach")),
"7.1": ("triangle", (["Shared goals", "Agreed tasks", "Therapeutic bond"], "Working alliance")),
"7.2": ("hub", (["Attending", "Empathic understanding", "Reflection", "Summarising", "Validation", "Non-verbal attunement"], "Active therapeutic\nlistening")),
"7.3": ("flow_h", (["Notice signs of rupture", "Acknowledge & explore", "Respond without defensiveness", "Re-negotiate goals & tasks", "Restore collaboration"],), {}),
"8.1": ("grid", (["Attending", "Open-ended questions", "Reflection", "Paraphrasing", "Summarising", "Empathy", "Silence", "Affirmation"], 4), {}),
"8.2": ("matrix", ("Challenge →", "Support →", {"BL": "Disengaged\nlow support · low challenge", "BR": "Challenging\nwithout support", "TL": "Supportive\nwithout challenge", "TR": "Balanced\nsupport & challenge"}), {"fs": 10}),
"8.3": ("flow_h", (["Define the problem", "Generate alternatives", "Evaluate consequences", "Choose a course of action", "Implement the plan", "Review the outcome"],), {}),
"9.1": ("cycle", (["Define the assessment question", "Gather information", "Interpret findings", "Conceptualise", "Share & plan with client", "Review & reassess"], "Assessment process")),
"9.2": ("venn3", (["Biological", "Psychological", "Social"], "Integrated assessment")),
"9.3": ("target", (), {}),
"9.4": ("hub", (["Openness", "Conscientiousness", "Extraversion", "Agreeableness", "Neuroticism"], "Five-Factor Model\nof personality")),
"9.5": ("hub", (["Purpose & question", "Reliability & validity", "Fairness & population fit", "Burden & feasibility", "Cost & access", "Interpretation competence"], "Instrument selection")),
"9.6": ("cycle", (["Presenting", "Predisposing", "Precipitating", "Perpetuating", "Protective"], "Five Ps\nframework")),
"9.7": ("cycle", (["Trigger situation", "Threat appraisal", "Anxiety & arousal", "Avoidance / safety behaviours", "Short-term relief"], "Anxiety\nmaintenance cycle")),
"9.8": ("hub", (["Biological factors", "Psychological processes", "Social context", "Developmental history", "Cultural influences", "Protective factors"], "Integrated case\nconceptualisation")),
"10.1": ("flow_h", (["Engagement & assessment", "Conceptualisation & goals", "Intervention", "Monitoring & review", "Termination & follow-up"],), {}),
"10.2": ("venn3", (["Best available research evidence", "Professional expertise", "Client characteristics, culture & preferences"], "Evidence-based practice")),
"10.3": ("flow_h", (["Precontemplation", "Contemplation", "Preparation", "Action", "Maintenance"],), {"note": "Movement between stages is normal; reassessment is continuing review, not a formal extra stage."}),
"10.4": ("flow_h", (["Opening &\nreview", "Agenda\nsetting", "Core therapeutic\nwork", "Summary of\nlearning", "Closing &\nfollow-up"],), {"note": "Example session structure — actual time allocation should reflect client needs."}),
"10.5": ("lines", (["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"], [("Psychological distress", [7.8, 7.4, 6.9, 7.2, 6.1, 5.4, 5.8, 4.6]), ("Daily functioning", [3.2, 3.8, 4.4, 4.1, 5.2, 5.9, 6.3, 7.0])]), {"ylabel": "Fictional rating (0–10)", "note": "Fictional illustrative data — not derived from clinical research."}),
"10.6": ("flow_h", (["Review outcome data", "Revisit conceptualisation", "Check alliance & engagement", "Consider barriers & context", "Adjust plan or refer", "Document & monitor"],), {}),
"10.7": ("hub", (["Counsellor", "General practitioner", "Mental health specialist", "Social worker", "Family / support person", "Educator or employer"], "Client")),
"10.8": ("lines", (["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"], [("Academic anxiety", [8.0, 7.6, 7.0, 6.8, 5.9, 5.5, 4.8, 4.2]), ("Confidence", [2.5, 3.0, 3.4, 4.2, 4.8, 5.6, 6.2, 7.0])]), {"ylabel": "Fictional rating (0–10)", "note": "Fictional data illustrating outcome monitoring, not actual clinical findings."}),
"11.1": ("hub", (["Ethical accountability", "Legal accountability", "Professional standards", "Organisational accountability", "Scientific accountability", "Social accountability"], "Professional\naccountability")),
"11.2": ("grid", (["Autonomy", "Beneficence", "Nonmaleficence", "Justice", "Fidelity", "Veracity"], 3), {}),
"11.3": ("flow_h", (["Identify the dilemma", "Gather information & principles", "Consider alternatives", "Consult appropriately", "Decide on a course", "Document & review"],), {}),
"11.4": ("hub", (["Privacy & confidentiality", "Informed consent", "Competence & boundaries", "Data security", "Access & equity"], "Digital counselling ethics")),
"12.1": ("iceberg", (), {}),
"12.2": ("venn4", (["Culture & ethnicity", "Gender", "Socioeconomic position", "Age & disability"], "Lived experience")),
"12.3": ("minority", (), {}),
"12.4": ("matrix", ("Adoption of new culture →", "Maintenance of heritage culture →", {"BL": "Marginalisation\nlow maintenance · low adoption", "BR": "Assimilation\nlow maintenance · high adoption", "TL": "Separation\nHigh maintenance · low adoption".replace("High", "high"), "TR": "Integration\nhigh maintenance · high adoption"}), {}),
"12.5": ("concentric", (["Client–counsellor relationship", "Community", "Institution", "Public policy"], "Client"), {"note": "Advocacy operates at every ecological level, from the relationship outward."}),
"13.1": ("dual_continuum", (), {}),
"13.2": ("hub", (["Biological influences", "Psychological processes", "Social relationships", "Living conditions", "Culture & values"], "Mental health")),
"13.3": ("vuln", (), {}),
"13.4": ("hpa", (), {}),
"13.5": ("hub", (["Thoughts", "Physical sensations", "Feelings", "Behaviours"], "Anxiety")),
"13.6": ("inverted_u", (), {}),
"13.7": ("triangle", (["View of self\n“I am inadequate”", "View of world\n“The world is against me”", "View of future\n“Things will not improve”"], "Negative\ncognitive triad")),
"13.8": ("hub", (["Safety", "Trustworthiness & transparency", "Peer support", "Collaboration & mutuality", "Empowerment, voice & choice", "Cultural & gender responsiveness"], "Trauma-informed\npractice")),
"13.9": ("dual_process", (), {}),
"13.10": ("hub", (["Autonomy", "Environmental mastery", "Personal growth", "Positive relations with others", "Purpose in life", "Self-acceptance"], "Psychological well-being\n(Ryff)")),
"13.11": ("pyramid", (["Indicated intervention — individuals with early signs", "Selective prevention — at-risk groups", "Universal promotion — whole population", "Treatment & recovery within the care system"],), {}),
"13.12": ("lines", (["Point 1", "Point 2", "Point 3", "Point 4"], [("Perceived stress", [7.6, 6.8, 5.9, 5.1]), ("Subjective well-being", [3.4, 4.1, 4.9, 5.8])]), {"ylabel": "Fictional rating (0–10)", "note": "Fictional outcome ratings illustrating possible change over time."}),
"14.1": ("hub", (["Educational settings", "Healthcare & hospitals", "Occupational settings", "Community services", "Rehabilitation services", "Private & non-profit practice", "Humanitarian settings", "Correctional & forensic"], "Practice settings")),
"14.2": ("venn4", (["Partnership", "Acceptance", "Compassion", "Evocation"], "MI spirit")),
"14.3": ("hub", (["Medical & functional", "Vocational", "Psychosocial", "Independent living", "Family & community"], "Rehabilitation counselling")),
"14.4": ("jdr", (), {}),
"14.5": ("hexagon", (), {}),
"14.6": ("flow_h", (["Ensure safety", "Calm & stabilise", "Assess needs", "Provide practical assistance", "Connect with social supports", "Share information & link to services"],), {}),
"14.7": ("pyramid", (["Specialised services", "Focused, non-specialised supports", "Community & family supports", "Basic services & security"],), {}),
"14.8": ("hub", (["Counsellor", "Medical & specialist care", "Social services", "Educator or employer", "Family & carers", "Community organisations"], "Client")),
"14.9": ("cycle", (["Assess needs", "Plan programme", "Implement", "Monitor", "Evaluate outcomes", "Improve & sustain"], "Programme\ndevelopment cycle")),
"14.10": ("bars", (["Well-being", "Functioning", "Coping", "Participation"], [("Initial scores", [45, 42, 48, 40]), ("Later scores", [68, 65, 72, 63])]), {"ylabel": "Standardised score (0–100)", "note": "Hypothetical scores; higher = more positive functioning."}),
"15.1": ("venn2", ("Scientific research", "Professional practice", "Scientist–practitioner")),
"15.2": ("flow_h", (["Identify the problem", "Review the literature", "Questions & framework", "Select a design", "Collect data", "Analyse data", "Interpret & disseminate"],), {"note": "Actual research often moves iteratively between stages."}),
"15.3": ("mediation", (), {}),
"15.4": ("scatter_panels", (), {}),
"15.5": ("mixed", (), {}),
"15.6": ("target", (), {}),
"15.7": ("venn3", (["Best available research evidence", "Professional expertise", "Client characteristics, culture & preferences"], "Evidence-based practice")),
"15.8": ("forest", (), {}),
"15.9": ("flow_h", (["Online access & intake", "Consent, identity & suitability check", "Secure counselling session", "Secure notes & communication", "Follow-up, escalation or referral"],), {}),
"15.10": ("triangle", (["Confidentiality", "Integrity", "Availability"], "Information security")),
"15.11": ("flow_h", (["Define purpose & limits", "Assess risk, bias & privacy", "Human professional supervision", "Validate output before use", "Monitor outcomes & review"],), {"note": "Responsible AI use keeps an accountable human professional in control."}),
"15.12": ("bars", (["Intervention group", "Comparison group"], [("Mean reported stress", [4.8, 6.9])]), {"ylabel": "Mean self-reported stress", "err": [0.55, 0.62], "note": "Hypothetical illustrative data — not actual research findings. Lower = less reported stress."}),
"16.1": ("hub", (["Knowledge", "Assessment skills", "Therapeutic skills", "Ethics", "Cultural responsiveness", "Reflective practice", "Research literacy", "Digital competence"], "Integrated practice")),
"16.2": ("cycle", (["Assess", "Conceptualise", "Plan collaboratively", "Intervene", "Monitor outcomes", "Review & revise"], "Integrated counselling\nprocess")),
"16.3": ("cycle", (["Presenting", "Predisposing", "Precipitating", "Perpetuating", "Protective"], "Five-P\nconceptualisation")),
"16.4": ("lines", (["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"], [("Psychological distress", [7.5, 7.1, 6.4, 6.7, 5.6, 5.0, 4.7, 4.2]), ("Coping confidence", [2.8, 3.3, 4.0, 4.3, 5.1, 5.7, 6.4, 7.0]), ("Participation", [3.0, 3.4, 4.2, 4.0, 4.9, 5.5, 6.1, 6.8])]), {"ylabel": "Hypothetical rating (0–10)", "note": "Illustrative scores only — not actual clinical data or a validated instrument."}),
"16.5": ("lines", (["S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9", "S10"], [("Therapeutic progress", [3.0, 3.8, 4.6, 4.1, 5.2, 6.0, 5.5, 6.6, 7.4, 7.8])]), {"ylabel": "Progress (illustrative)", "note": "Progress is commonly nonlinear: setbacks do not necessarily mean failure.", "annotate": (3, 4.1, "Setback —\nexamination period")}),
"16.6": ("cycle", (["Description", "Feelings", "Evaluation", "Analysis", "Conclusion", "Action plan"], "Gibbs' reflective\ncycle")),
"16.7": ("columns3", ([("Formative", "Develop knowledge\n& professional skills"), ("Normative", "Standards, ethics\n& accountability"), ("Restorative", "Support & sustainable\nprofessional functioning")],), {}),
"16.8": ("stairs", (["Foundational learning", "Supervised practice", "Early-career practice", "Experienced practice", "Advanced leadership"],), {"note": "Actual development is individual and not necessarily linear (dashed curve)."}),
"16.9": ("hub", (["Individual resources", "Peer & supervisory support", "Organisational resources", "Professional community"], "Sustainable\nprofessional practice")),
"16.10": ("flow_h", (["Identify the problem", "Gather information", "Consider alternatives", "Assess evidence & risks", "Consult appropriately", "Decide, document & review"],), {}),
}

def main():
    missing = []
    for fid in sorted(SPECS, key=lambda s: [int(x) for x in s.split(".")]):
        entry = SPECS[fid]
        kind, args = entry[0], entry[1]
        kw = entry[2] if len(entry) > 2 else {}
        fn = getattr(F, kind)
        fn(*args, path=P(fid), **kw)
    # verify all expected 1.x-16.x sequence exists in specs
    print("generated:", len(SPECS), "figures ->", OUT)
    for f in sorted(os.listdir(OUT)):
        print(" ", f, os.path.getsize(os.path.join(OUT, f))//1024, "KB")

if __name__ == "__main__":
    main()
