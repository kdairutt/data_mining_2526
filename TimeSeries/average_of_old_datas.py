#Forecasting Method: Using previous datas' average as the forecast

def forecast(tseries):
    forecastes = [sum(tseries[:i]) / i for i in range(1, len(tseries))]
    return forecastes

def forecast_error(tseries): 
    fcasts = forecast(tseries)
    f_errors = []
    for i in range(1, len(tseries)):
        f_errors.append(tseries[i] - fcasts[i - 1])
    return f_errors

def abs_values(values): 
    return [abs(v) for v in values]

def abs_forecast_error(errors): 
    return abs_values(errors)

def sqrd_forecast_error(errors): 
    return [e ** 2 for e in errors]

def perc_forecast_error(tseries, errors): 
    return [(errors[i] / tseries[i + 1]) * 100 for i in range(len(errors))]

def abs_perc_forecast_error(errors):
    return abs_values(errors)

def average_of_older_datas(tseries): 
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
    values = average_of_older_datas(TimeSeries)
    i = 0
    for value in values:
        print(f"{headers[i]}\n")
        for v in value:
            print(f"{v}, ")
        i += 1
        print("-----------------------------")

if __name__ == "__main__":
    main()