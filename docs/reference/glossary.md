# Glossary

Here you will find the words that we use in this guide and in the app, explained in a simple way.

## The basics

**CGM**

Continuous Glucose Monitoring. A sensor that you wear on your body and that measures your glucose all day long.

**Sensor**

The part that is on your body and that measures the glucose. You change it every 10 to 15 days.

**Transmitter**

The part that sends the readings by Bluetooth. In some systems it is separate, like in the Dexcom G6. In others, it is inside the sensor.

**Reading**

A single glucose value with its time.

**Trend**

The arrow next to your glucose. It shows if you are stable, rising or falling, and how fast.

**Delta**

How much your glucose has changed since the last reading, for example **+5**.

**mg/dL and mmol/L**

The two units for glucose. 100 mg/dL is the same as 5.6 mmol/L.

**BG**

Blood glucose.

## How xDrip4iOS works

**Master**

The app connects to your own sensor by Bluetooth. See [Choose a data source](../getting-started/dataSource.md).

**Follower**

The app downloads the readings of another person from the internet. See [Follower mode](../connect/follower.md).

**Keep-alive**

The option that keeps the app awake when you are a follower. See [Background updates](../connect/follower.md#background-updates).

**Heartbeat device**

A Bluetooth device that wakes up the app when you are a follower. It doesn't provide readings. See [Follower Heartbeat devices](../connect/followerHeartbeat.md).

**Force-close**

To swipe an app away from the list of open apps. Never do this with xDrip4iOS, because it stops completely.

**Snooze**

To silence an alarm for some time. See [Snooze](../use/snooze.md).

**Alarm Type**

How an alarm behaves, such as its sound and if it can be heard in silent mode. See [Alerts and Notifications](../use/alertsAndNotifications.md).

**Shared Calendar**

A way to follow somebody by using a calendar on the iPhone. See [Shared Calendar follower](../connect/sharedCalendar.md).

## Sensors and connections

**Warm-up**

The time that a new sensor needs before it gives the first reading. It takes from 30 minutes to 2 hours.

**Sensor session**

The time from when a sensor is started until it is stopped.

**NFC**

The small antenna at the top of the iPhone. It reads a sensor or a pen when you hold it very close.

**Primary Mode**

xDrip4iOS controls the Dexcom sensor by itself.

**Coexistence Mode**

Another app, such as the Dexcom app or CamAPS, controls the Dexcom sensor and xDrip4iOS listens to the same readings.

**Bluetooth channel or slot**

One of the "doors" of a Dexcom sensor. Each device needs a different one.

**Transmitter ID**

The six characters that identify a Dexcom G6 transmitter.

**Pairing code**

The four numbers on the applicator of a Dexcom G7, ONE+ or Stelo.

**Receiver ID**

The eight characters that you need to connect again to a Libre 3. See [Save your Receiver ID](../connect/libre3.md#save-your-receiver-id).

**Gen 1 and Gen 2**

The two types of Libre 2. See [Supported regions](../connect/libre2.md#supported-regions).

**Anubis**

A Dexcom G6 transmitter that has been modified by the community to last for longer.

**Firmware**

The software inside a transmitter or another device.

**Backfill**

The readings that were missed and that arrive later, when the connection comes back.

**Read Success**

How many of the expected readings have arrived in the last 24 hours. See [Percentage of readings received](../use/devices.md#percentage-of-readings-received).

**Direct to Watch**

The Apple Watch receives the readings straight from the sensor, without the iPhone. See [Direct to Watch](../display/directToWatch.md).

## The value of the sensor

**Calibration**

To correct the sensor with the value of your blood glucose meter. See [When calibration is available](../use/sensor.md#when-calibration-is-available).

**Native Algorithm and xDrip Algorithm**

The two ways to calculate the glucose. The native one is automatic. The xDrip one must be calibrated.

**Raw value**

The value from the sensor before it is corrected.

**Offset**

An amount that is added to or subtracted from every reading. See [Glucose Adjustments](../use/glucoseAdjustments.md).

**Smoothing**

To remove the small jumps in the line of the chart.

**Sensor noise**

How much the readings jump up and down. See [Sensor Noise](../use/sensor.md#sensor-noise).

## Insulin and pumps

**Bolus**

A dose of fast insulin, normally for a meal or to correct a high value.

**Basal**

The slow insulin that your body needs all day long. It can be one or two injections per day, or small amounts from a pump.

**IOB**

Insulin On Board. The insulin that is still working in your body.

**COB**

Carbs On Board. The carbs that are still being absorbed.

**AID**

Automated Insulin Delivery. A system that controls an insulin pump automatically with the values of a sensor.

**OS-AID**

An open-source AID, such as Loop, iAPS, Trio or AAPS.

**Looping**

When an AID system is working and is adjusting the insulin.

**CAGE**

Cannula age. How long you have been using the small tube of your insulin pump.

## Statistics

**HbA1c**

A blood test from the laboratory that shows your average glucose of the last two or three months.

**GMI**

Glucose Management Indicator. An estimate of the HbA1c from the readings of your sensor.

**Time in Range (TIR)**

How much time you were between 70 and 180 mg/dL (3.9 to 10.0 mmol/L).

**Time in Tight Range (TITR)**

How much time you were between 70 and 140 mg/dL (3.9 to 7.8 mmol/L).

**CV**

Coefficient of Variation. How much your glucose goes up and down. Lower is better.

**AGP**

Ambulatory Glucose Profile. A chart that puts many days together to show your usual day.

**Data Capture**

How many of the expected readings are stored for a period.

## Apple and installation

**Complication**

One of the small items on the face of your Apple Watch.

**Live Activity**

The glucose on your lock screen that changes with each reading. See [Widgets and Live Activities](../display/widgetsLiveActivities.md).

**TestFlight**

The app from Apple that is used to install apps that are not in the App Store.

**Xcode**

The program for Mac that is used to build apps.

**Build**

A copy of the app that is ready to be installed. Each one has its own number.

**HealthKit**

The technical name of Apple Health.

## Services

**Nightscout**

A free website of your own where you can store your glucose and treatments. See [Nightscout](../services/nightscout.md).

**API secret and token**

The passwords of a Nightscout site. The API secret allows everything. A token only allows what you choose.

**CamAPS**

An app that controls an insulin pump automatically. See [Using xDrip4iOS with CamAPS](../connect/camAPS.md).
