from chatbot.firebase_config import save_alert

def generate_health_alert(user_id):
    """
    PURE HEALTH ALERT ONLY
    Saved ONCE
    """

    alert_message = (
        "⚠️ AI Health Alert\n\n"
        "Your symptoms may indicate a health risk.\n\n"
        "🚑 Please consult a doctor immediately if:\n"
        "- Fever lasts more than 2 days\n"
        "- Severe pain or breathing issues\n"
        "- Sudden weakness or dizziness\n\n"
        "💉 Vaccination Reminder:\n"
        "- Tetanus booster (every 10 years)\n"
        "- Hepatitis B if not completed\n"
        "- COVID booster if eligible\n\n"
        "This is an automated preventive alert."
    )

    save_alert(user_id, alert_message)