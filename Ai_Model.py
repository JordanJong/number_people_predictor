import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_squared_error
import numpy as np
from statsmodels.tsa.arima.model import ARIMA

csv_file = "data/Data.csv"

df = pd.read_csv(csv_file)
df['Date'] = pd.to_datetime(df['Date'])  # Convert 'Date' column to datetime
df.set_index('Date', inplace=True)  # Set 'Date' column as index

train = df[df.index < pd.to_datetime("10/3/2024")]
test = df[df.index >= pd.to_datetime("10/3/2024")]

plt.plot(train.index, train['People'], color="black", label='Train')
plt.plot(test.index, test['People'], color="red", label='Test')
plt.ylabel('People')
plt.xlabel('Date')
plt.xticks(rotation=45)
plt.title("Train/Test split")
plt.legend()


SARIMAXmodel = SARIMAX(train['People'], order = (6, 0, 6), seasonal_order=(1,1,1,7))
SARIMAXmodel = SARIMAXmodel.fit()

# y_pred = SARIMAXmodel.get_forecast(len(test.index))
# y_pred_df = y_pred.conf_int(alpha = 0.05) 
# y_pred_df["Predictions"] = SARIMAXmodel.predict(start = y_pred_df.index[0], end = y_pred_df.index[-1])
# y_pred_df.index = test.index
# y_pred_out = y_pred_df["Predictions"] 
# plt.plot(y_pred_out, color='Blue', label = 'SARIMA Predictions')
# plt.legend()
# rmse = np.sqrt(mean_squared_error(test["People"].values, y_pred_df["Predictions"]))
# print("RMSE: ", rmse)
# plt.show()

