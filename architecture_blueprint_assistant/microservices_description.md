# Microservices Architecture

EcoRide is divided into 8 independent services. Each one has its own database and can be deployed and scaled separately.

## Services
- **Auth Service**: Manages registration, login and access tokens.
- **User Service**: Stores the profiles of riders, drivers and companies, and verifies drivers and vehicles.
- **Ride Service**: Handles ride creation, booking, changes and cancellations, including recurring group rides.
- **Matching Service**: Finds the best rides by route, schedule and environmental impact.
- **Payment Service**: Calculates prices, processes charges and creates receipts.
- **Carbon Service**: Calculates the CO2 saved on each trip and manages the rewards.
- **Rating Service**: Stores the ratings of riders and drivers.
- **Notification Service**: Sends push notifications and emails.

## Interactions
- The **Frontend App** only communicates with the **API Gateway**, which checks the access token and sends each request to the correct service.
- The **Matching Service** asks the **Ride Service** for available rides and the **Rating Service** for driver ratings, using REST.
- When a ride is completed, the **Ride Service** publishes an event in the **Message Broker**.
- The **Payment Service** receives that event and charges the rider, and the **Carbon Service** calculates the CO2 saved.
- The **Notification Service** receives the ride and payment events and informs the users.
- A service never reads the database of another service. It uses its API or its events.
