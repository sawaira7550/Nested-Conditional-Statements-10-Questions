# Check the age requirement first.
# Inside the eligible age branch, check the test result and return the correct status.

def driving_licence_eligibility(age, passed_test):
    
    if age>=18:
        if (passed_test ):
            return "Eligible"
        else:
            return "Test not passed"
    else:
        return "Not Eligible"

age = int(input("Enter the Age: "))
passed_test = input("Did you pass the test? (yes/no): ").strip().lower() == "yes"
print(driving_licence_eligibility(age,passed_test))
