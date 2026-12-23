# Using xDrip4iOS with CamAPS

Many people ask us if they can use xDrip4iOS and CamAPS on the same iPhone. **It depends on your sensor.**

| Your sensor | Can you use both apps? |
| --- | --- |
| Dexcom G6 | **Yes**, in **Coexistence Mode** |
| Dexcom G7 | **Yes**, in **Coexistence Mode** |
| Libre 2, Libre 2 Plus, Libre 3 or Libre 3 Plus | **No** |

Not every sensor works with CamAPS in every country. Check the [CamAPS website](https://camdiab.com/faq) to see which ones are available for you.

!!! danger "CamAPS always comes first"
    CamAPS uses the sensor to control your insulin. **Never** change its settings, remove its Bluetooth permission or disconnect its sensor to make xDrip4iOS work.

## Why does the sensor make a difference?

CamAPS and xDrip4iOS do not talk to each other. Both of them need to receive the readings from the sensor.

- A **Dexcom** sensor lets a second app listen to the same readings. CamAPS controls the sensor and xDrip4iOS just listens.
- A **Libre** sensor only talks to one app. If xDrip4iOS had the connection, CamAPS would lose it.

This is how the sensors are made. It is not a fault in either of the apps and there is no setting that can change it.

## CamAPS with Dexcom G6

1. Open CamAPS and check that it has a recent reading.
2. In xDrip4iOS, select **Master** in **Settings > Data Source**.
3. Open **Devices > + > CGM** and select **Dexcom G6/ONE**.
4. Select **Coexistence Mode**. This is very important.
5. Enter the transmitter ID.
6. Select **Scan** and wait for up to 10 minutes.
7. Check that there is a new reading on **Home**.

![Dexcom G6 connection mode choices](../img/screenshots/ios/dexcom-g6-connection-mode.png)

More information in [Dexcom G6 and ONE](dexcomG5G6One.md).

## CamAPS with Dexcom G7

1. Start the sensor in CamAPS and wait until it has a recent reading.
2. In xDrip4iOS, select **Master** in **Settings > Data Source**.
3. Open **Devices > + > CGM** and select **Dexcom G7/ONE+/Stelo**.
4. Select **Coexistence Mode**.
5. Leave the Bluetooth name empty.
6. Select **Scan** and wait for up to 10 minutes.
7. Check that there is a new reading on **Home**.

![xDrip4iOS explanation of Dexcom Coexistence Mode](../img/screenshots/ios/dexcom-connection-coexistence.png)

More information in [Dexcom G7, ONE+ and Stelo](dexcomG7OnePlusStelo.md).

!!! warning
    **Do not** select **Primary Mode**. xDrip4iOS would try to control the sensor and CamAPS could lose its readings.

## What to remember when you use both

- Always start, stop and calibrate the sensor in **CamAPS**.
- Leave CamAPS running in the background. If you swipe it away, both apps stop receiving readings.
- Leave the alarms of CamAPS enabled. If the two apps wake you up for the same thing, disable the one in xDrip4iOS.

## CamAPS with Libre 2 or Libre 3

xDrip4iOS can't connect to a Libre sensor that CamAPS is using.

There is no CamAPS option in Follower mode either. If your readings are already being sent by CamAPS to a service that xDrip4iOS can follow, you could use [Follower mode](follower.md) with that service. Check with CamAPS which services are available for your system.

## If the readings stop in xDrip4iOS

1. Look at **CamAPS** first. Does it have a recent reading?
2. If **not**, fix the problem in CamAPS. xDrip4iOS will continue by itself after that.
3. If **yes**, open **Devices** in xDrip4iOS and check that you are using **Coexistence Mode**.

Please don't delete the sensor from xDrip4iOS because of a short gap.
