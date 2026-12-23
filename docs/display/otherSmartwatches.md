# Other smartwatches

xDrip4iOS only has its own app for the **Apple Watch**. There isn't one for Garmin, Fitbit, Xiaomi, Amazfit or any other brand.

But this doesn't mean that you can't see your glucose on them. There are two ways to do it.

## With the notifications of the iPhone

This is the easiest way. If your watch shows the notifications of your iPhone, it will also show the ones from xDrip4iOS.

1. Open **Settings > Alerts and Notifications > Notifications** in xDrip4iOS.
2. Enable **Glucose Notifications**.
3. Choose how often you want them.
4. In the app of your watch, allow the notifications of xDrip4iOS.

You will also see your alarms on the watch. Test them first, because each watch works in a different way.

## With Nightscout

There are watch faces and apps made by other people that can read your glucose from [Nightscout](../services/nightscout.md).

![Process diagram showing a glucose uploader sending readings to Nightscout, then a third-party Watch app downloading them](../img/illustrations/other-watch-data-path.png)

1. xDrip4iOS sends the readings to your Nightscout site.
2. The app on your watch downloads them from there.

To set it up:

1. Check that your readings are arriving in Nightscout.
2. Search for "Nightscout" in the app store of your watch.
3. Install one and enter the address of your site. If it asks you for a password, use a **token** that can only read and not your API secret.

Both your iPhone and your watch need the internet, and the readings will arrive some minutes later.

!!! note
    We don't make these apps, so we can't help you with them. If the value on your watch is old, open Nightscout in a web browser. If it is recent there, the problem is in the watch and you should contact the person who made the app.
