# User Stories - Carpool Connect

### User Story 1
As an employee, I want to register with my company email so that I only share rides with verified coworkers.

**Acceptance Criteria**:
- Only emails from the domain of a registered company are accepted.
- The user receives a verification link that expires after 24 hours.
- An account that is not verified cannot search for or offer rides.

**Priority**: MVP

### User Story 2
As an employee, I want to save my home area, workplace and schedule so that I receive matches that fit my commute.

**Acceptance Criteria**:
- The user can save a pickup area, a workplace, and arrival and departure times.
- The exact home address is not shown to other users.
- Changes in the profile are used in the next search.

**Priority**: MVP

### User Story 3
As a driver, I want to offer a ride with my available seats so that I can share fuel costs.

**Acceptance Criteria**:
- The driver enters the route, date, time and number of seats (1 to 6).
- The ride appears in the search results after it is published.
- The system does not accept rides with a date in the past.

**Priority**: MVP

### User Story 4
As a passenger, I want to search for rides near my route so that I can find a coworker to travel with.

**Acceptance Criteria**:
- The results show rides within 2 miles of the pickup point and 30 minutes of the selected time.
- Each result shows the driver, time, available seats and cost.
- If there are no results, the user can create an alert for that route.

**Priority**: MVP

### User Story 5
As a passenger, I want to request a seat in a ride so that I can confirm my trip.

**Acceptance Criteria**:
- The driver receives a notification and can accept or reject the request.
- The number of available seats decreases when the request is accepted.
- A ride without available seats cannot receive more requests.

**Priority**: MVP

### User Story 6
As a driver, I want to create a recurring ride so that I do not have to publish the same trip every week.

**Acceptance Criteria**:
- The driver can select the days of the week and an end date.
- One day can be cancelled without cancelling the others.
- Passengers can join one day or all the days.

**Priority**: High

### User Story 7
As a participant, I want to receive a notification when a ride changes so that I can plan another way to travel.

**Acceptance Criteria**:
- Everyone in the ride is notified within 1 minute of a change or cancellation.
- The notification shows the old and the new information.
- A cancelled ride shows other available rides for the same time.

**Priority**: High

### User Story 8
As a participant, I want to send messages to my carpool group so that I can coordinate without sharing my phone number.

**Acceptance Criteria**:
- Only the driver and the accepted passengers can read and write messages.
- Phone numbers and personal emails are not shown.
- The user can report a message.

**Priority**: High

### User Story 9
As a passenger, I want to see my part of the cost so that I know how much to pay before the trip.

**Acceptance Criteria**:
- The cost is calculated with the distance and the number of people in the ride.
- The amount is shown before the seat is requested.
- The user can see the history of costs per month.

**Priority**: High

### User Story 10
As a participant, I want to rate the people I travel with so that others can choose reliable coworkers.

**Acceptance Criteria**:
- A rating from 1 to 5 can only be sent after the ride is completed.
- Each person can rate each participant once per ride.
- The profile shows the average rating and the number of rides.

**Priority**: Medium

### User Story 11
As a company administrator, I want to manage the employee accounts so that only current employees use the platform.

**Acceptance Criteria**:
- The administrator can see, activate and deactivate the accounts of their company.
- A deactivated user cannot log in, and their future rides are cancelled.
- The administrator cannot see the data of other companies.

**Priority**: Medium

### User Story 12
As a company administrator, I want to see a monthly impact report so that I can measure the savings and emissions.

**Acceptance Criteria**:
- The report shows completed rides, money saved and CO2 avoided.
- The report can be filtered by month and downloaded as CSV.
- The report shows totals for the company, without data of individual employees.

**Priority**: Low
