# Supported systems

xDrip4iOS supports the systems listed below. Regional sensor revisions and manufacturer changes can affect compatibility.

Use this page to narrow down the correct setup route. A product name alone cannot confirm that your exact regional sensor or another app's Bluetooth connection will work. Open the linked guide before adding a device.

## Direct CGM devices

- [**Dexcom G6/ONE**](../connect/dexcomG5G6One.md): Includes compatible Anubis G6 transmitters. Requires a six-character transmitter ID. Use Coexistence Mode or a separate Bluetooth channel when another app or device also connects.
- [**Dexcom G7/ONE+/Stelo**](../connect/dexcomG7OnePlusStelo.md): Choose Primary Mode for a direct connection or Coexistence Mode when another app controls the connection.
- [**Libre 2/2+ EU**](../connect/libre2.md): Supported European Libre 2 and Libre 2 Plus variants. The November 2026 Libre 2 Plus EU 84 revision requires version 7.3.0 or later. Use an NFC scan and keep Bluetooth permission disabled for the Libre app when it started the sensor. xDrip4iOS supports compatible Gen 2 models and can start a new Libre 2 or Libre 2 Plus sensor.
- [**Libre 3/3 Plus**](../connect/libre3.md): Compatible Libre 3 and Libre 3 Plus sensors. Use an NFC scan. Keep the Receiver ID when xDrip4iOS starts the sensor.
- [**MiaoMiao**](../connect/libreTransmitters.md): Supported Libre sensors with a charged MiaoMiao transmitter attached.
- [**Nano/Bubble/Bubble Mini**](../connect/libreTransmitters.md): Supported Libre sensors with a charged transmitter attached.
- [**Medtrum Nano Pump**](../connect/medtrum.md): Medtrum TouchCare Nano CGM relayed by the pump. EasyPatch must remain active in the background and receive readings.

!!! info
    Dexcom G5 remains fully supported internally. It has been removed from the user-facing data source list and general documentation because it is now very obsolete. Existing users can continue to use it.

### Important connection differences

- Dexcom G6 and ONE can use **Primary Mode** or **Coexistence Mode**. Coexistence is intended for use with the official Dexcom app or CamAPS.
- In Primary Mode, **Bluetooth Channel** normally uses `Slot 2: Mobile App (Default)`. `Slot 1: Receiver or Pump` leaves the Mobile App channel available for another phone app but can prevent a receiver or pump from connecting.
- Compatible Anubis G6 transmitters are recognised automatically and can provide additional transmitter information, a shorter warm-up, extended transmitter life, transmitter reset controls, and an experimental third Bluetooth channel.
- Dexcom G7, ONE+, and Stelo can use **Primary Mode** or **Coexistence Mode**. Primary Mode requires the four-digit pairing code from the current applicator. Coexistence Mode relies on the official Dexcom app, CamAPS, or another compatible app and that app must remain running and receiving readings.
- Libre 2 and Libre 2 Plus EU connect after an NFC scan. Bluetooth permission for the Libre app must remain disabled.
- Libre 3 and Libre 3 Plus connect directly after an NFC scan. Start a new sensor in xDrip4iOS, reconnect an active sensor with its Receiver ID, or use the experimental import from the original app.
- MiaoMiao, Bubble, and Nano devices are separate rechargeable transmitters attached to a compatible Libre sensor.
- Medtrum Nano Pump is the Medtrum patch pump connection. It is not a separate CGM named Nano. The EasyPatch app must remain running and receiving readings.

A sensor that is already running can normally be added without restarting it. Follow the device guide and keep the existing session active.

### CamAPS

xDrip4iOS can work alongside CamAPS when CamAPS uses a supported Dexcom sensor. It cannot receive direct readings from a Libre 2 or Libre 3 sensor while CamAPS is using that sensor. This is a difference in how the sensors connect to the iPhone, not a fault in either app. See [Using xDrip4iOS with CamAPS](../connect/camAPS.md).

## Follower sources

- Nightscout
- LibreLinkUp
- LibreLinkUp Russia
- Dexcom Share
- Shared Calendar
- CareLink
- Medtrum EasyView

Shared Calendar can receive Calendar Share readings from any release of the app, including xDrip4iOS and Zukka. The source and follower can use different releases.

Follower sources need internet access and a source account, site, or calendar that already contains current readings. They do not connect to the physical sensor on the follower iPhone.

## Follower Heartbeat devices

The app can use a Libre/Generic, Dexcom G7/ONE+/Stelo, or OmniPod device as a background heartbeat. A heartbeat device does not provide glucose data to xDrip4iOS. It only helps Follower mode check for new readings in the background.

The heartbeat device is optional and separate from the selected follower source. It must be added in the **Devices** tab and selected under **Settings > Data Source > Keep-alive**.

## Direct to Watch

Supported Dexcom G6, Anubis, and G7-family devices can provide readings directly to Apple Watch. The iPhone and Watch must use separate Bluetooth slots. G7-family devices require Primary Mode and the current pairing code. See [Direct to Watch](../display/directToWatch.md).

Direct to Watch also supports [manual switching for compatible Libre sensors](../display/directToWatch.md#switch-a-libre-sensor-between-iphone-and-watch). Check the active sensor screen for **Direct to Watch** before attempting to switch collection.

## Treatment devices

xDrip4iOS supports [NovoPen 6 and NovoPen Echo Plus](../connect/novoPen.md) for insulin dose import and [CareSens Dual](../connect/careSensDual.md) for blood glucose and ketone import.

## Not available as direct CGM choices

xDrip4iOS does not provide direct CGM choices for Dexcom G4, Medtronic, Eversense, or GlucoMen systems. Some of these systems can still be usable indirectly if their readings are uploaded to a supported follower service.

!!! note
    "Not available as a direct choice" is different from "cannot be viewed." Check whether the system can publish readings to Nightscout, LibreLinkUp, Dexcom Share, Shared Calendar, CareLink, or Medtrum EasyView.
