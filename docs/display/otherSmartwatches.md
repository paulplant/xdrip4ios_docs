# Other smartwatches

xDrip4iOS has no direct companion app for Fitbit, Garmin, Xiaomi, or Amazfit devices.

Some third-party watch faces and apps can read data from Nightscout. In that arrangement:

1. xDrip4iOS or another uploader sends readings to Nightscout.
2. The third-party watch app downloads readings from Nightscout.
3. The watch vendor and third-party app control update timing.

![Process diagram showing a glucose uploader sending readings to Nightscout, then a third-party Watch app downloading them](../img/illustrations/other-watch-data-path.png)

*Process diagram, not a screenshot. xDrip4iOS does not control when a third-party Watch app downloads or displays readings.*

Follow the instructions supplied by the watch app. Do not enter your main Nightscout API secret when a restricted access token can provide the required read access.

Before troubleshooting the watch face, open Nightscout in a browser and check that the newest reading is current. If Nightscout is current but the watch is not, the remaining delay is in the third-party watch path.

Third-party smartwatch software is not part of xDrip4iOS. Its compatibility can change independently.
