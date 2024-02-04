# Predicting the number of people
## Phase 1
### Arduino 
Uses Arduino and ultrasonic sensor as the input/data generator. We can determine the number of people walking into the room by looking at the ultrasonic sensor's value, once it reaches below certain threshold, it means someone walked past. Other than this, we also need other features, these include: 
- Only sending the data at an interval ( 1 hour)
- Set a conditional counter such that it does not increase the number of people every millisecond
- Publish the message to MQTT (Using public MQTT broker, Hivemq)
## Phase 2
### Uses HTML to create a webpage that displays the data in the form of a graph.
### Creating a database to log the data onto a CSV file.
The database will have the number of people walking into the room per hour, and it is separated by the days. 
## Phase 3
### LSTM
Using LSTM to create an AI model to predict the time when there is the most poeple walking into the room. 
### Front-End for users
Create another HTML webpage, this time allow the user to input the timing, which then the program will run through the input with the AI model and predict how many people will be going into the room at that timing.
