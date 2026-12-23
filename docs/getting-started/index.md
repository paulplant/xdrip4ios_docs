# Start here

In this page, we will go through everything that you need to do to start using xDrip4iOS, in the correct order.

It will take about 15 minutes, plus the warm-up time if you start a new sensor.

## Before you begin

You will need:

- an iPhone with iOS 16.2 or newer, or an iPad with iPadOS 16.2 or newer
- a [compatible sensor](../index.md#compatible-sensors), or access to the readings of the person that you want to follow
- a blood glucose meter, because you should always have another way to check your glucose.

!!! important
    **Do not** connect your sensor from the Bluetooth menu in your iPhone Settings. You must do it from inside xDrip4iOS.

## The steps

1. [Install xDrip4iOS](../install/install.md).
2. Open the app and allow the [permissions](permissions.md) that it asks for.
3. [Choose your units](firstSetup.md#select-the-glucose-unit), mg/dL or mmol/L.
4. [Choose Master or Follower](dataSource.md).
5. [Connect your sensor](../connect/cgm.md) or [set up the service that you want to follow](../connect/follower.md).
6. Wait until you see a **recent** glucose value on **Home**.
7. [Check your alarms](../use/alertsAndNotifications.md) and test that you can hear them.
8. Create your first [backup](../use/dataManagement.md).

!!! tip
    Don't set up Nightscout, Apple Health, the Watch app and the widgets all at the same time. Wait until your readings are arriving correctly and then add them one by one. If something stops working, you will know exactly why.

## Can I keep using the app of my sensor?

It depends on the sensor:

| Sensor | Can both apps work at the same time? |
| --- | --- |
| Dexcom G6, ONE, G7, ONE+ and Stelo | **Yes**, if you choose **Coexistence Mode** |
| Libre 2 and Libre 2 Plus | **No**. You must disable the Bluetooth permission of the Libre app. |
| Libre 3 and Libre 3 Plus | **No**. The Libre app will stop receiving readings. |
| Medtrum Nano | **Yes**, and the EasyPatch app must always be running |

If you are a follower, this doesn't affect you.
