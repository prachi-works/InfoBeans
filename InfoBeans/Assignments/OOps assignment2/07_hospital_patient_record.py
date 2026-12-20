class Patient:
    total_patients = 0

    def __init__(self, patient_id, name, disease, doctor):
        self.patient_id = patient_id
        self.name = name
        self.disease = disease
        self.doctor = doctor
        Patient.total_patients += 1

    def display_details(self):
        print("Patient ID:", self.patient_id)
        print("Name:", self.name)
        print("Disease:", self.disease)
        print("Doctor:", self.doctor)

    def change_doctor(self, new_doctor):
        self.doctor = new_doctor

    @classmethod
    def from_string(cls, data):
        patient_id, name, disease, doctor = data.split("-")
        return cls(int(patient_id), name, disease, doctor)


if __name__ == "__main__":
    patient = Patient.from_string("201-Amit-Fever-DrSharma")
    patient.display_details()
    patient.change_doctor("Dr Verma")
    print("Updated doctor:", patient.doctor)
    print("Total patients:", Patient.total_patients)
