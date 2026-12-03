def book_appointment(patient_id, doctor_id, date_slot):
    return {
        "status": "Confirmed",
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "slot": date_slot
    }
