# Supported systems

This page has the full list of sensors, services and devices that work with xDrip4iOS, together with their limits. Please check it **before** you buy something.

The makers sell different versions of the same sensor in different countries, and they also change them from time to time. If you are not sure about yours, ask in the [support group](../troubleshoot/reportingIssues.md) first.

## Direct CGM devices

These connect to your iPhone by Bluetooth.

| System | Do I need to calibrate? | Can I also use the official app? | Direct to Watch |
| --- | --- | --- | --- |
| [Dexcom G6 and ONE](../connect/dexcomG5G6One.md) | No, if you use the sensor code | Yes, in **Coexistence Mode** | Yes, if the transmitter ID starts with `8` or it is an Anubis |
| [Dexcom G7, ONE+ and Stelo](../connect/dexcomG7OnePlusStelo.md) | No | Yes, in **Coexistence Mode** | Yes, in **Primary Mode** |
| [Libre 2 and Libre 2 Plus](../connect/libre2.md) from Europe | Only with the xDrip Algorithm | No, you must disable its Bluetooth permission | Yes, you change over by hand |
| [Libre 2 and Libre 2 Plus](../connect/libre2.md) from the United States, Canada, Australia and Latin America | No | No, you must disable its Bluetooth permission | No |
| [Libre 3 and Libre 3 Plus](../connect/libre3.md) | No | No | Yes, you change over by hand |
| [Libre with MiaoMiao](../connect/libreTransmitters.md) | Only with the xDrip Algorithm | Depends on the sensor | No |
| [Libre with Nano, Bubble or Bubble Mini](../connect/libreTransmitters.md) | Only with the xDrip Algorithm | Depends on the sensor | No |
| [Medtrum Nano Pump](../connect/medtrum.md) | In the Medtrum app | Yes, EasyPatch must be running | No |

### Versions that you should know about

- **Libre 2 and Libre 2 Plus from the United States, Canada, Australia and Latin America** need xDrip4iOS **7.4.0** or newer. They also have some [limits](../connect/libre2.md#gen-2-differences).
- **Libre 2 Plus EU 84**, which is the European version from November 2026, needs xDrip4iOS **7.3.0** or newer.

If your app is older, [update it](../install/update.md) before you put on the sensor.

!!! info "Dexcom G5"
    The Dexcom G5 still works, but it is now very old, so we have removed it from most of the documentation. Select `Dexcom G6/ONE` if you still use one.

### Important connection differences

- **Dexcom** sensors can send their readings to two apps at the same time. This is why you can use xDrip4iOS together with the Dexcom app or CamAPS.
- **Libre** sensors can only be connected to **one** app at a time.
- **MiaoMiao and Bubble** are separate devices that you attach on top of the sensor. They have their own battery, which you must charge.
- **Medtrum** readings come through the pump and not directly from the sensor. This is why you need to choose the Nano **Pump**.

### CamAPS

xDrip4iOS can work together with CamAPS if you use a Dexcom sensor. It can't do it with a Libre 2 or a Libre 3. See [Using xDrip4iOS with CamAPS](../connect/camAPS.md).

## Follower sources

| Service | Whose account do I use? |
| --- | --- |
| [Nightscout](../connect/nightscoutFollower.md) | The site address, with a token or API secret |
| [LibreLinkUp and LibreLinkUp Russia](../connect/libreLinkUp.md) | Your own LibreLinkUp account, after you have been invited |
| [Dexcom Share](../connect/dexcomShareFollower.md) | The Dexcom account of the person who wears the sensor |
| [Shared Calendar](../connect/sharedCalendar.md) | No account. A calendar is shared with you. |
| [CareLink](../connect/careLink.md) | A Care Partner account |
| [Medtrum EasyView](../connect/medtrumEasyView.md) | A patient or care-giver account |

All of them need the internet. The other person must also have it, because their phone has to send the readings.

## Follower Heartbeat devices

These help to keep the app awake when you are a follower. They do **not** provide glucose readings.

- `Libre/Generic`
- `Dexcom G7/ONE+/Stelo`
- `OmniPod`

See [Follower Heartbeat devices](../connect/followerHeartbeat.md).

## Direct to Watch

This lets your Apple Watch receive the readings directly from the sensor, so you can leave your iPhone at home. See [Direct to Watch](../display/directToWatch.md).

## Treatment devices

- [NovoPen 6 and NovoPen Echo Plus](../connect/novoPen.md), to import your insulin doses.
- [CareSens Dual](../connect/careSensDual.md), to import your blood glucose and ketone checks.

## Not available as direct CGM choices

You can't connect directly to a **Dexcom G4**, **Medtronic**, **Eversense** or **GlucoMen** sensor.

This doesn't always mean that you can't use the app. Medtronic users can follow [CareLink](../connect/careLink.md). For the others, if the readings are already being sent to Nightscout by another app, you can follow Nightscout.
