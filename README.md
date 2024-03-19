# Number of People Predictor
Using AI (SARIMA) to predict the amount of people that will enter my room on a given date
# Demo 
[people_predictor.webm](https://github.com/JordanJong/number_people_predictor/assets/127584672/4b0efa13-d515-4ce9-ab49-ea089b11884c)
# Data Collection
Using Arduino and Ultrasonic Sensor to count the amount of people entering and exiting the room.
# SARIMA
Since the data collected shown a spike in the weekends, so we can use a seasonal AI model
![Data_People](https://github.com/JordanJong/number_people_predictor/assets/127584672/71d162d6-4660-426a-ae75-0ac08d30925e)
# Parameter settings
```
SARIMAXmodel = SARIMAX(train['People'], order = (6, 0, 6), seasonal_order=(1,1,1,7))
```
This settings was tested to produce the lowest RSME 
## Train/Test split
The train/test split was decided using the 80/20 rule with 80 per cent of the data are used for training and the rest for testing. Here is a picture of a visualization of that.

# AI accuracy (RSME)
RSME is used to determined the accuracy of the model

