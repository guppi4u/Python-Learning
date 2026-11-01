"""Birthday Paradox Simulation, by Al Sweigart al@inventwithpython.com
     2. Explore the surprising probabilities of the "Birthday Paradox".
     3. More info at https://en.wikipedia.org/wiki/Birthday_problem
     4. View this code at https://nostarch.com/big-book-small-python-projects
     5. Tags: short, math, simulation"""

# importing date and time

import datetime
import random


# getting birthday

def getBirthdays(numOfBirthdays):

    # creating empty list of birthdays

    birthdays = []

    for i in range(numOfBirthdays):
        # The year is unimportant for our simulation, as long as all
        # birthdays have the same year.

        startOfYear = datetime.date(2001, 1, 1)

        # getting random day in year
        randomNumOfDays = datetime.timedelta(random.randint(0, 364))

        birthday = startOfYear + randomNumOfDays
        # adding birthday to birthdays list
        birthdays.append(birthday)

    return birthdays

# getting birthday matching


def getMatch(birthdays):
    """Returns the date object of a birthday that occurs more than once
    in the birthdays list."""

    if len(birthdays) == len(set(birthdays)):
        return None  # All birthdays are unique, so return None.

    for a, birthdayA in enumerate(birthdays):
        # the slice notation [a + 1:] means "from position a+1 onwards"
        for b, birthdayB in enumerate(birthdays[a+1:]):
            if birthdayA == birthdayB:
                return birthdayA  # Return matching birthday

    # display intro

    print('''Birthday Paradox, by Al Sweigart...''')  # Display welcome message


# creating tuple of months
MONTHS = ('Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
          'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec')

while True:
    print('How many birthdays shall I generate? (Max 100)')
    response = input('> ')
    # checking if user response is decimal and is in range 0 and 100
    if response.isdecimal() and (0 < int(response) <= 100):
        numBDays = int(response)  # convert response into int
        break

print()

#  Display the Generated Birthdays

print('Here are', numBDays, 'birthdays:')

# get birthday as store it in birthday variable
birthdays = getBirthdays(numBDays)

# enumerate over it and print with space as delimiter
for i, birthday in enumerate(birthdays):
    if i != 0:
        print(', ', end='')
    monthName = MONTHS[birthday.month - 1]
    dateText = f'{monthName} {birthday.day}'
    print(dateText, end='')


# Check for Matching Birthdays
match = getMatch(birthdays)
if match != None:
    monthName = MONTHS[match.month - 1]
    dateText = f'{monthName} {match.day}'
else:
    print('there are no matching birthdays.')

# Run 100,000 Simulations

simMatch = 0
for i in range(100_000):
    if i % 10_000 == 0:  # Every 10,000 iterations, print progress
        print(i, 'simulations run...')
    # Generate a new set of random birthdays
    birthdays = getBirthdays(numBDays)
    if getMatch(birthdays) != None:
        simMatch = simMatch + 1  # If a match exists, increment the counter


# Calculate and Display Results

probability = round(simMatch / 100_000 * 100, 2)
print('Out of 100,000 simulations of', numBDays, 'people, there was a')
print('matching birthday in that group', simMatch, 'times. This means')
print('that', numBDays, 'people have a', probability, '% chance of')
print('having a matching birthday in their group.')
