Alright. This time are gonna us a public API. lets use https://open-meteo.com/ since it doesnt require an API key.
Question we are trying to answer: How does the temperature change ovver the next 7 days in my city? 
The city in question being berkeley

create fetch.py that calls the API and saves the raw data into data.json
then in a file called analyze.py, load the data.json, pulling out the numbers necessary and make a line chart saved as trend png