import pytest

from patients import Patient
#from cad_part import TibialPart
#from cad_part import FemoralPart
#from cad_part import InsertPart


#fixing the input
@pytest.fixture(params=[
    (1001, "Aaron", 38, "Knee Replacement"),
    (1002, "Kevin", 45, "Knee Replacement"),
    (1003, "Sam", 29, "Knee Replacement"),
])
def valid_patient(request):
    print("Creating patient")
    #return Patient(1001, "Aaron", 38, "Knee Replacement")
    return Patient(*request.param)

#checking valid name
@pytest.fixture(params=["Aaron", "Kevin", "Sam"])
def patient_with_valid_name(request):
    return Patient(1001, request.param, 45, "Knee Replacement")

#checking valid age
@pytest.fixture(params=[1,2,119,120])
def patient_with_valid_age(request):
    return Patient(1001, "Sam", request.param, "Knee Replacement")

#invalid patient
@pytest.fixture(scope="function")
def invalid_patient():
    return Patient(1002, "", 150, "Knee Replacement")

# Use params inside @pytest.fixture instead of @pytest.mark.parametrize
@pytest.fixture(params=['1001', 10.5, ""])
def patient_with_invalid_id(request):
    return Patient(request.param, "Sami", 45, "Knee Replacement")

@pytest.fixture(params=[0, -1, 121, 150])
def patient_with_invalid_age(request):
    return Patient(1006, "KK", request.param, "Knee Replacement")

@pytest.fixture(params=["", "   ", None])
def patient_with_invalid_surgery(request):
    return Patient(1001, "Aaron", 38, request.param)