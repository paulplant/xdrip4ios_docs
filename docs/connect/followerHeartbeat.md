# Follower Heartbeat devices

A heartbeat device can help Follower mode check for new readings while xDrip4iOS is in the background. It does not supply glucose readings.

Bluetooth activity from the selected device gives xDrip4iOS an opportunity to wake and check the configured follower source. The glucose still comes from Nightscout, Dexcom Share, Shared Calendar, CareLink, LibreLinkUp, or Medtrum EasyView.

## Choose a heartbeat device

Open **Devices**, select **+**, then choose **Follower Heartbeat**. Select the family that matches the device you want to use.

![Choose a Follower Heartbeat device family](../img/screenshots/ios/follower-heartbeat-family-choices.png)

*The chooser lists the supported heartbeat families. None of these choices changes the follower service that supplies glucose.*

- **Libre/Generic** uses Bluetooth activity from a Libre device or another compatible device.
- **Dexcom G7/ONE+/Stelo** uses Bluetooth activity from that sensor family.
- **OmniPod** uses Bluetooth activity from a compatible pod.

## Set it up

1. Configure Follower mode and confirm that **Home** receives current readings while xDrip4iOS is open.
2. Add the matching **Follower Heartbeat** family from **Devices > +**.
3. Follow the prompt for that family. For **Libre/Generic** and **Dexcom G7/ONE+/Stelo**, enter the device name shown in **iPhone Settings > Bluetooth**. See the family-specific notes below before connecting.
4. Wait for the device to connect, then check its status in **Devices**.
5. Open **Settings > Data Source > Keep-alive** and select **Heartbeat**.
6. After xDrip4iOS has been in the background, check the reading time on **Home**.

The follower source remains the selected online service or shared calendar. If that source is unavailable, the heartbeat cannot create a glucose reading.

!!! info
    The heartbeat is a background opportunity, not a second glucose source. A connected heartbeat does not prove that the online source has a fresh reading or that iOS will wake the app at an exact time.

### Libre or Generic

Before adding this heartbeat, force-close the app that normally controls the Bluetooth device, such as LibreLink. This gives xDrip4iOS a chance to connect to the device.

When prompted, enter the device name shown in **iPhone Settings > Bluetooth**. The gray `000000000000` text in the field is a placeholder. It is not a device name or a value to copy.

![Enter the Bluetooth device name for a Libre/Generic heartbeat](../img/screenshots/ios/follower-heartbeat-device-name.png)

*Force-close the controlling app first. Enter the actual Bluetooth name from iPhone Settings, then select **OK**. The example prompt is not connected to a real sensor.*

![Libre/Generic heartbeat before scanning or connecting](../img/screenshots/ios/follower-heartbeat-libre-generic.png)

*A newly added device shows **Not Scanning** until you start the scan. The blank Bluetooth name and **Waiting...** signal status mean this simulator has not connected to a device.*

After xDrip4iOS connects, reopen the controlling app if you still need it. Some devices may not allow both apps to connect at the same time.

Compatible devices can show their battery level on the device information screen. The battery row appears only when the device provides a supported value. Select the value to open **Battery History**.

#### Subscription mode

The **Subscriptions** section is available for a `Libre/Generic` heartbeat.

- **Single** automatically selects one supported Bluetooth channel and keeps subscriptions to a minimum. If that subscription fails, xDrip4iOS tries another supported channel.
- **All** subscribes to every supported Bluetooth channel so that activity from any of them can provide a heartbeat.

Use **Single** unless heartbeat activity is unreliable with the device. A change is applied on the next connection.

### Dexcom G7, ONE+, or Stelo

Enter the Bluetooth name shown under **iPhone Settings > Bluetooth** when prompted. The official Dexcom app must still be configured correctly for the sensor. The heartbeat connection does not replace that app or turn the sensor into a direct xDrip4iOS data source.

### OmniPod

Keep the pod near the iPhone while xDrip4iOS scans. The pod continues to be controlled by its normal system. xDrip4iOS uses only its Bluetooth activity as a heartbeat.

## Check that it is working

Open the heartbeat in **Devices** and confirm that it is active. Then return to **Settings > Data Source** and confirm that **Keep-alive** is set to **Heartbeat**.

The data source section at the bottom of **Home** shows the follower source and background method. Always check the reading time. A connected heartbeat cannot provide a reading when the follower service, calendar sync, or internet connection is unavailable.

Select **Signal Strength** on the heartbeat screen to check its Bluetooth reception. Devices that stay connected show a live two-minute chart while the screen is open.

## Battery use and limitations

Heartbeat normally has less effect on iPhone battery life than the audio-based keep-alive modes. It depends on regular Bluetooth activity from the selected device and cannot guarantee that iOS will allow every background check.
