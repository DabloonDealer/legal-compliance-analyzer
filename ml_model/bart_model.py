from transformers import pipeline

classifier = pipeline("zero-shot-classification", model="facebook/bart-large-mnli")

gdpr_labels = [
    "Data Minimization", "Purpose Limitation", "Storage Limitation",
    "Data Subject Rights", "Consent Management", "Data Protection by Design",
    "Data Breach Notification", "Cross-border Data Transfer"
]

dpdp_labels = [
    "Data Principal Rights", "Consent and Notice", "Data Processing Limitations",
    "Data Security Safeguards", "Grievance Redressal", "Data Localization",
    "Significant Data Fiduciary", "Data Protection Board"
]

def analyze_compliance(text, threshold=0.5):
    # Run classifier for GDPR
    gdpr_result = classifier(text, gdpr_labels, multi_label=True)
    gdpr_scores_dict = dict(zip(gdpr_result['labels'], gdpr_result['scores']))
    
    gdpr_compliant = [label for label, score in gdpr_scores_dict.items() if score >= threshold]
    gdpr_non_compliant = [label for label, score in gdpr_scores_dict.items() if score < threshold]
    
    gdpr_score = (len(gdpr_compliant) / len(gdpr_labels)) * 100
    gdpr_suggestions = [f"Improve GDPR compliance for {label}" for label in gdpr_non_compliant]

    # Run classifier for DPDP
    dpdp_result = classifier(text, dpdp_labels, multi_label=True)
    dpdp_scores_dict = dict(zip(dpdp_result['labels'], dpdp_result['scores']))

    dpdp_compliant = [label for label, score in dpdp_scores_dict.items() if score >= threshold]
    dpdp_non_compliant = [label for label, score in dpdp_scores_dict.items() if score < threshold]
    
    dpdp_score = (len(dpdp_compliant) / len(dpdp_labels)) * 100
    dpdp_suggestions = [f"Improve DPDP compliance for {label}" for label in dpdp_non_compliant]

    # Overall average
    overall_score = (gdpr_score + dpdp_score) / 2

    return {
        "gdpr_score": round(gdpr_score, 1),
        "gdpr_compliant_labels": gdpr_compliant,
        "gdpr_suggestions": gdpr_suggestions[:3],
        "dpdp_score": round(dpdp_score, 1),
        "dpdp_compliant_labels": dpdp_compliant,
        "dpdp_suggestions": dpdp_suggestions[:3],
        "overall_compliance_score": round(overall_score, 1),
    }
