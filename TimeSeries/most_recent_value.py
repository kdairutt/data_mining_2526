#Forecasting Method: Using the most recent value as the forecast.

def forecast(tseries): #returns a list containing the values of forecasts of the time series
    forecasts = [tseries[i] for i in range(len(tseries) - 1)]
    return forecasts

def forecast_error(tseries): #returns a list containing the values of forecast errors of forecasted time series
    fcasts = forecast(tseries)
    f_errors = [tseries[i] - fcasts[i - 1] for i in range(1, len(fcasts) + 1)]
    return f_errors

def abs_values(values): #returns the absolute values of the parameter given
    return [abs(v) for v in values]

def abs_forecast_error(errors): #for absolute forecast errors
    return abs_values(errors)

def sqrd_forecast_error(errors): #for squared forecast errors
    return [e ** 2 for e in errors]

def perc_forecast_error(tseries, errors): #for percentage forecast errors
    return [(errors[i] / tseries[i + 1]) * 100 for i in range(len(errors))]

def abs_perc_forecast_error(errors): #for absolute p.f.e
    return abs_values(errors)

def most_recent_value(tseries): 
    forecasts = forecast(tseries)
    forecastErrors = forecast_error(tseries)
    absForecastErrors = abs_forecast_error(forecastErrors)
    squaredForecastErrors = sqrd_forecast_error(forecastErrors)
    percentageForecastErrors = perc_forecast_error(tseries, forecastErrors)
    absPercentageForecastErrors = abs_perc_forecast_error(percentageForecastErrors)

    return [
            forecasts,
            forecastErrors,
            absForecastErrors, 
            squaredForecastErrors, 
            percentageForecastErrors, 
            absPercentageForecastErrors
            ]
    
def main():
    headers = [
               "Tahminler", 
               "Tahmin Hataları", 
               "Mutlak Tahmin Hataları", 
               "Kareleri Alınmış Tahmin Hataları",
               "Yüzdelik Tahmin Hataları",
               "Mutlak Yüzdelik Tahmin Hataları"
               ]
    
    TimeSeries = [17,21,19,23,18,16,20,18,22,20,15,22]
    values = most_recent_value(TimeSeries)
    i = 0
    for value in values:
        print(f"{headers[i]}\n")
        for v in value:
            print(f"{v}, ")
        i += 1
        print("-----------------------------")

if __name__ == "__main__":
    main()