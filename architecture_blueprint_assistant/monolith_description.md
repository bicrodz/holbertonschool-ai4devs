# Monolithic Architecture

EcoRide is built as one backend application. All the modules share the same code, are deployed together and use one database.

- **Frontend App**: iOS and Android apps for riders and drivers, and web dashboard for companies and administrators.
- **Backend Monolith**: Single application that receives every request and sends it to the correct module.
- **Authentication and User Module**: Manages login, sessions, profiles, driver verification and ratings.
- **Ride Matching Module**: Connects riders and drivers by route, schedule and environmental impact, including recurring group rides.
- **Payments Module**: Calculates prices, processes payments and creates receipts.
- **Carbon Tracking Module**: Calculates the CO2 saved on each trip and manages the rewards.
- **Notification Module**: Sends messages when a ride is accepted, changed or cancelled.
- **Database**: Stores users, rides, payments, ratings and CO2 data in one place.
