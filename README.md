# Number of People Predictor
Using AI (SARIMA) to predict the amount of people that will enter my room on a given date
# Demo 
[people_predictor.webm](https://github.com/JordanJong/number_people_predictor/assets/127584672/4b0efa13-d515-4ce9-ab49-ea089b11884c)
# Data Collection
Using Arduino and Ultrasonic Sensor to count the amount of people entering and exiting the room.
![IMG_5188](https://github.com/JordanJong/number_people_predictor/assets/127584672/00c20bc6-0e46-48bd-b31a-921eced0f95a)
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
![train_test_predictor](https://github.com/JordanJong/number_people_predictor/assets/127584672/0c09cef3-ee16-4d46-92a7-811e5d9e70b5)

# AI accuracy (RSME)
RSME is used to determined the accuracy of the model
![predictor_result](https://github.com/JordanJong/number_people_predictor/assets/127584672/1436f7ae-1b9f-4e9d-b0ae-3e712ec9b772)
