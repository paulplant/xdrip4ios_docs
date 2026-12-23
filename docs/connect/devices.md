# M5Stack and M5StickC

The **M5Stack** and the **M5StickC** are small screens that you can put on your desk or next to your bed to see your glucose. xDrip4iOS sends the value to them by Bluetooth.

They only **show** the glucose. They don't connect to your sensor and they don't replace your alarms.

This is a project for people who enjoy doing things themselves. You need to buy the device and install the software on it from a computer.

## Prepare the device

Install the software that we have made for your model. It must be the correct one.

- M5Stack: [JohanDegraeve/M5_NightscoutMon](https://github.com/JohanDegraeve/M5_NightscoutMon)
- M5StickC: [JohanDegraeve/M5_StickC_xdrip_iOS](https://github.com/JohanDegraeve/M5_StickC_xdrip_iOS)

Follow the instructions there. Check your exact model before you start, because the software for another model might not work.

## Add the display

1. Check that **Home** has a recent reading.
2. Turn on the M5 and keep it close to the iPhone.
3. Open **Devices > + > M5Stack** and select your model.
4. On the device screen, select **Scan** and wait until it is found.
5. If you see **Connect**, select it.
6. Wait for the next reading and check that it is shown on the M5.

![Choose the M5Stack or M5StickC model](../img/screenshots/ios/m5stack-type-choices.png)

![New M5Stack device before scanning](../img/screenshots/ios/m5stack-device-scan.png)

## Configure the display

In **Settings > Sharing and Services > M5Stack**, you can change:

- **Text Color**
- **Password**, if the software of your device needs one. Don't share it with anybody.

![M5Stack settings for text color and Bluetooth password](../img/screenshots/ios/m5stack-settings.png)

Select the device in the **Devices** tab to change the background colour, the brightness and the rotation. With an M5Stack, you can also see the battery and turn it off.

## If it does not connect

- Is the M5 close to the iPhone? It uses Bluetooth, so it needs to be within a few metres.
- Did you install the software from the links above? Other Nightscout software for these devices will not connect to xDrip4iOS.
- Is the password the same in the app and in the device?
- Turn the M5 off and on again.

If it is connected but the value is old, look at **Home**. The M5 can't show a newer value than xDrip4iOS has.
