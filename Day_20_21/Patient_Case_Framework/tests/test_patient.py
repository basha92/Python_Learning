import pytest

from validation import PatientValidator


#testing all data
@pytest.mark.valid_patient
def test_valid_patients(valid_patient):   #pass the fixture instead of values.
    assert PatientValidator.validate(valid_patient) is True

#testing name
@pytest.mark.valid
def test_valid_name(patient_with_valid_name):
    assert PatientValidator.validate(patient_with_valid_name) is True

#testing age
@pytest.mark.valid
def test_valid_age(patient_with_valid_age):
    assert PatientValidator.validate(patient_with_valid_age) is True