# Libre with MiaoMiao or Bubble

The MiaoMiao and the Bubble are small devices, called *transmitters*, that you attach on top of a Libre sensor. They scan the sensor for you and send the data to xDrip4iOS by Bluetooth.

## Do I need one?

| Your sensor | Do you need a transmitter? |
| --- | --- |
| Libre 1 | **Yes**, because this sensor doesn't have Bluetooth |
| Libre 2 or Libre 2 Plus | **No**. You can [connect directly](libre2.md). |
| Libre 3 or Libre 3 Plus | **No**. You can [connect directly](libre3.md). |

!!! warning "Check the firmware before you buy"
    Not every transmitter can read every sensor. It depends on the type and region of the sensor, and on the *firmware*, which is the software inside the transmitter. Ask the maker of the transmitter if it can read your exact sensor.

## Supported app choices

- `MiaoMiao`
- `Nano/Bubble/Bubble Mini`

## Connect

1. Start the sensor with the Libre app or a Libre reader, and check that it is working.
2. Charge the transmitter completely.
3. Attach it on top of the sensor. It must be flat and in the correct position.
4. If you use another app with this transmitter, disable its Bluetooth permission in your iPhone Settings. Only one app can be connected.
5. In xDrip4iOS, open **Devices > + > CGM** and select your transmitter.
6. On the device screen, select **Scan**.
7. Leave the iPhone next to you for 10 to 15 minutes.
8. Check that there is a new reading on **Home**.

![MiaoMiao device screen before scanning](../img/screenshots/ios/miaomiao-scan.png)

If the sensor is already running, it will not be restarted.

## Device information

Select the transmitter in **Devices** to see the type of sensor, its serial number and its status, together with the firmware and battery of the transmitter.

The **battery** is the one in the transmitter and not in the sensor. Set up a [Transmitter Battery Low](../use/alertsAndNotifications.md) alarm so that you don't forget to charge it. The default value is 20%.

When you charge it, you will not receive any readings, so do it when you are awake.

## When you change the sensor

Take the transmitter off the old sensor and attach it to the new one. You don't need to delete it from xDrip4iOS, because the app recognises the new sensor.

## Algorithm and Calibration Type

If your sensor allows it, you can choose how the glucose value is calculated:

- **Native Algorithm** is automatic and you don't need to calibrate. Most people should use this.
- **xDrip Algorithm** needs you to calibrate with a blood glucose meter. Read [When calibration is available](../use/sensor.md#when-calibration-is-available) first.

With the **xDrip Algorithm**, you can also choose the **Calibration Type**. Leave it on **Standard**.

!!! warning
    **Multi-point** calibration is only for advanced users. It can give dangerous results if it's not done correctly.

## If it does not connect

- Is the transmitter charged? This is the most common reason.
- Is it flat on top of the sensor? A small movement can be enough to stop it from reading the sensor.
- Is another app connected to it?
- Have you selected the correct type in xDrip4iOS?

If it says that it is **connected** but there are no readings, the Bluetooth is working but the transmitter can't read the sensor. Check the position first and then check that its firmware is compatible with your sensor.

If you see gaps in your readings, open [Read Success](../use/devices.md#percentage-of-readings-received).
