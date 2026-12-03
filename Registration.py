# Input Collect Registration Information
name = input('Please enter your name:')
participant_type = input('Enter participant type: (s for student, e for employee, g for guest): ')
registration_day = int(input('Enter registration day (from 1 through 7): '))
workshop = input('Enter optional workshop selection (y/n): ')
evening_session = input('Enter Evening-session selection (y/n): ')

# Processing
# Participant Type Description (s = Student, e = Employee, g = Guest)

if participant_type == 's':
    base_fee = 45
    type_desc = "Student"
elif participant_type == 'e':
    base_fee = 70
    type_desc = "Employee"
else:
    base_fee = 95
    type_desc = "Guest"

# Determine registration discount

if participant_type == 's' and (registration_day == 1 or registration_day == 2):
    discount = base_fee * 0.20
elif participant_type == 'e' and (registration_day == 1 or registration_day ==2 or registration_day == 3):
    discount = base_fee * 0.10
else:
    discount = 0.00

# Determine workshop fee
if workshop == 'y':
    workshop_fee = 30.00
else:
    workshop_fee = 0.00

# Determine evening parking fee

if evening_session == 'y' and workshop == 'y' and (participant_type == 's' or participant_type == 'e'):
    parking_fee = 0.00
elif evening_session == 'y' and participant_type == 'g':
    parking_fee = 12.00
else:
    parking_fee = 0.00

# Calculate Final Registration Cost
final_reg_cost = base_fee - discount + workshop_fee + parking_fee

# Determine registration category
if final_reg_cost <= 60.00:
    reg_category = 'Budget Registration'
elif final_reg_cost <= 100.00:
    reg_category = ('Standard Registration')
else:
    reg_category = 'Premium Registration'

# Output Display the 5 inputs
fspec = '.2f'
print('\nRegistration Summary: ')

print('Participant Name:            ', name)
print('Participant Type:            ', type_desc)
print('Base registration Fee:       $',format(base_fee, fspec))
print('Early-registration discount: $',format(discount, fspec))
print('Workshop fee:                $',format(workshop_fee, fspec))
print('Evening parking fee:         $',format(parking_fee, fspec))
print('Final registration cost:     $',format(final_reg_cost, fspec))
print('Registration category:       ',reg_category)
