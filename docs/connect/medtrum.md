# Medtrum Nano Pump

If you use a Medtrum TouchCare Nano sensor together with a Medtrum Nano Pump, xDrip4iOS can receive the readings on the same iPhone.

## How does it work?

The sensor sends its readings to the **pump**. The Medtrum **EasyPatch** app connects to the pump, and xDrip4iOS listens to the same readings.

This means three things:

- You must select the **Pump** in xDrip4iOS and not the sensor.
- The EasyPatch app must always be **running and connected**.
- If EasyPatch doesn't have a reading, xDrip4iOS won't have one either.

xDrip4iOS only reads the glucose. It **can't** control your pump or change your insulin.

If you don't have the pump, or if you want to follow somebody else, use [Medtrum EasyView](medtrumEasyView.md) instead.

## Connect

1. Open **EasyPatch** and check that it is connected and that it has a recent reading. If **not**, fix this first.
2. Leave EasyPatch running in the background. **Don't** swipe it away.
3. In xDrip4iOS, check that **Master** is selected in **Settings > Data Source**.
4. Open **Devices > + > CGM** and select **Medtrum Nano Pump**.
5. On the device screen, select **Scan**.
6. Wait for a few minutes and check that there is a new reading on **Home**.

![Medtrum Nano Pump device screen before scanning](../img/screenshots/ios/medtrum-nano-scan.png)

## Starting, stopping and calibrating

You do all of this in the Medtrum app. xDrip4iOS will see the start time of the sensor by itself.

If your sensor is already running, connecting xDrip4iOS will not restart it.

## Alarms

You can use all of the glucose alarms in xDrip4iOS. There is no battery alarm for this device, so use the one in EasyPatch.

Keep the **pump alarms** of EasyPatch enabled. xDrip4iOS does not know if there is a problem with your pump.

## OS-AID sharing

You **can't** share the readings of this sensor with Loop, iAPS or Trio. xDrip4iOS blocks it because of concerns about the accuracy, and there is no way to change this.

Everything else works in the normal way, including Nightscout.

## If readings stop

1. Open **EasyPatch**. Does it have a recent reading?
2. If **not**, the problem is in the Medtrum system. Fix it there first.
3. If **yes**, open xDrip4iOS and select the pump in **Devices** to check the connection.
4. Leave both apps in the background and wait for 10 minutes.

Please don't delete the device because of a short gap. When you replace the pump or its base, you might need to add it again.
