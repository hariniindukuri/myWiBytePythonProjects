
import random
from datetime import datetime, timedelta

def append_s(name):
    return name + 's'

print('Welcome to Cornerstone Real Estate')
print('We have a huge collection of luxury properties')
print('Please indicate your preferences.\n')

specs = ['City', 'Type', 'Bedroom', 'Price Range', 'Style', 'Amenity']

# Corrected mapping for dictionary keys
specs_new = ['Cities', 'Types', 'Bedrooms', 'Price Ranges', 'Styles', 'Amenities']

master_dict = dict.fromkeys(specs_new)

# Master Dictionaries
master_dict['Cities'] = ['Monaco', 'Dubai', 'Zurich', 'Singapore', 'London']
master_dict['Types'] = ['Villa', 'Penthouse', 'Mansion', 'Luxury apartment', 'Bungalow']
master_dict['Bedrooms'] = ['3', '4', '5', '6', '7+']
master_dict['Price Ranges'] = ['INR 40 Cr - 60 Cr', 'INR 60 Cr - 80 Cr', 'INR 80 Cr - 100 Cr', 'INR 100 Cr - 150 Cr', 'INR 150 Cr+']
master_dict['Styles'] = ['Modern', 'Contemporary', 'Classic', 'Minimalist', 'Mediterranean']
master_dict['Amenities'] = ['Swimming Pool', 'Gym', 'Spa', 'Security', 'Parking', 'Home theatre']

# Collect user preferences
user_choice = {}

for i, spec in enumerate(specs):
    user_choice[spec] = input(
        'Any preference for ' + spec +
        ' (These are the available options): ' +
        ', '.join(master_dict[specs_new[i]]) +
        '\n'
    )

# Print user preferences for confirming choices
print('\n' + '=' * 35)
print('YOUR SELECTED PREFERENCES:')
print('=' * 35)

for spec in specs:
    print(spec + ': ' + user_choice[spec])

# Ask for confirmation
confirm = input('\nAre you sure you want to proceed with these preferences? (yes/no): ')

if confirm.strip().lower() == 'yes':

    # Generate 8 to 11 properties based on user preferences
    selected = []

    for i in range(random.randint(8, 11)):
        house = {}

        for j, spec in enumerate(specs):
            pref = user_choice[spec].strip()

            if pref.lower() != 'no':
                house[spec] = pref
            else:
                house[spec] = random.choice(master_dict[specs_new[j]])

        selected.append(house)

    print('\nHere are ' + str(len(selected)) +
          ' properties that match your preferences:\n')

    # Output property details
    print(f"{'No.':<6}", end='')

    for spec in specs:
        print(f'{spec:<25}', end='')

    print()
    print('-' * (6 + 25 * len(specs)))

    for idx, house in enumerate(selected, 1):
        print(f'{idx:<6}', end='')

        for spec in specs:
            print(f'{house[spec]:<25}', end='')

        print()

    # Property selection
    while True:
        try:
            pick = int(input('\nPick any property option number: ')) - 1

            if 0 <= pick < len(selected):
                break
            else:
                print('Invalid option! Please choose a number from the list.')

        except ValueError:
            print('Please enter a valid number.')

    chosen_house = selected[pick]
    house_type = chosen_house['Type']

    # Custom upgrades dictionary
    upgrades = {
        'Villa': ['Private Garden', 'Infinity Pool', 'Outdoor Lounge'],
        'Penthouse': ['Rooftop Terrace', 'Private Elevator', 'Sky Lounge'],
        'Mansion': ['Private Cinema', 'Wine Cellar', 'Grand Ballroom'],
        'Luxury apartment': ['Smart Home System', 'Designer Furniture', 'Balcony Upgrade'],
        'Bungalow': ['Landscaped Garden', 'Private Patio', 'Outdoor Kitchen']
    }

    print(f'\nCustom upgrades available for your {house_type}:')
    print(', '.join(upgrades[house_type]))

    acc = input('Which upgrade would you like? : ')

    print(f'Added {acc} to your {house_type}!')

    # Booking announcement
    booking_date = (datetime.now() + timedelta(days=8)).strftime('%A, %B %d, %Y')

    city = chosen_house['City']
    bedrooms = chosen_house['Bedroom']
    style = chosen_house['Style']
    amenity = chosen_house['Amenity']
    price = chosen_house['Price Range']

    print('\n' + '🏡 ' * 15)
    print('✨ CONGRATULATIONS! YOUR DREAM HOME AWAITS! ✨')
    print('=' * 50)

    print(f'Your {style} {house_type} in {city} is officially reserved!')
    print(f'Featuring {bedrooms} bedrooms and {amenity}.')

    print('✨ Property Highlights:')
    print(f'   • Architecture: {style}')
    print(f'   • Property Type: {house_type}')
    print(f'   • Location: {city}')
    print(f'   • Bedrooms: {bedrooms}')
    print(f'   • Special Upgrade: {acc}')

    print('-' * 50)

    print(f'🏡 Your property booking confirmation is scheduled for {booking_date}.')
    print(f'💳 Total Property Value: {price}')
    print('Please contact our team to complete the booking process.')

    print('Thank you for choosing Cornerstone Real Estate!')
    print('🏡 ' * 15)

else:
    print('\nPreferences not confirmed. Try running it again :).')
