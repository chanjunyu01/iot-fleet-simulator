# IoT Fleet Simulator
This is a simple browser-based simulator for simulating a telemetric app that monitors machinery's operation data (e.g. Battery Level), displayed on a dashboard.

![Sample Dashboard](Sample_UI.png)

## Machine Data Generation (Initialisation)
I started with a simple model of an electrical machine, with physical states like **Power ON/OFF** and **Battery Level** that are randomly generated every time the simulator is started.

I have also generated random voltage and current draw values (specified within a certain range), to simulate that the machines have sensors that monitor voltage and current.

Finally, there is a "Status Log" and "Warning Count" for monitoring and recording the statuses of the machines in the event of any abnormalities.

All of the above are stored in a Python dictionary for easy access afterwards. The machines are now "initialised" for further actions.

## Data Checking and Validation
After initialising the machines with randomly generated operation data, I passed several functions to check and validate data accordingly. In particular, the functions will _Check_, _Feedback_ and _React_ based on certain pre-defined conditions.

For example, if the current draw of the machine has exceeded an expected max value (_Check_), there will be an update to the Status warning user that there is an over-current issue (_Feedback_), and the machine will be shut down for safety reasons (_React_). This simulates the function of a telemetric device that displays real-time data on the telemetric app and implement safety cut-off to machines in the event of a safety breach.

## Machine logic
There are a few functions that runs behind-the-scenes as the script is running.

- **Battery Drain**: Depending on the state of the machine, the battery_drain function will continue to drain the battery, until < 1% of battery left.
- **Check Over-current**: If the Status of the machine is "Critical", a cut-off function will run and switch off the power supply of the machine.

![Sample Over Current](Shutdown_due_to_over-current.png)

- **Check Irregular Voltage**: If the machine's voltage across the system is irregular (i.e. outside of pre-defined range), the system will flag a "Warning". If "Warning" is flagged more than 3 times, the cut-off function will run and switch off power.

![Sample Irregular Voltage](shutdown_irregular_voltage_gif.gif)

## Data Visualisation
The machinery's data is displayed in 2 formats: line graph, and table.

The line graph is used to display Battery Level over time, while a table is for listing updated fleet data that is "fetched" from the dictionary every 5 seconds. There is also another table to display the initial generated data for the user to do comparison and logic-checking.

## What I Learned
This is a mini starter project for me to develop a Python-based app, deploy locally and then hosting on a website, while implementing DevOps practices via Git, Docker and CI/CD.

Creating a CI/CD pipeline helps with easing deployment, as codes that are pushed to the remote repo gets validated, built and deployed automatically onto the intended environment.

Deployment of the app locally while hosting on a public URL has taught me the basics of exposing local ports to agents like ngrok.

## How to improve
Firstly, deployment on cloud server.

As the app is currently deployed locally and hosted on a website using ngrok to create a tunnel between my local environment and ngrok servers, this meant that the app can only be run when my local environment (i.e. my PC) is running 24/7. The next step would be to deploy the app on a cloud server such as AWS, such that the website can be accessed at any time.

Secondly, using a database.

The app is re-initialised every time the website refreshes, as the data that is generated is stored locally and is wiped out the moment the scripts rerun. Therefore, the next step would be to store the data in a database (e.g. AWS RDS), and make the script runs by retrieving data from the database. This will make the simulator more realistic, akin to how a real telemetry device works on a real-world machine.