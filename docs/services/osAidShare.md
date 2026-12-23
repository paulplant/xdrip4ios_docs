# OS-AID Share

An **OS-AID** is an open-source automated insulin delivery system, such as **Loop**, **iAPS** or **Trio**. These apps control an insulin pump and they need a glucose reading every 5 minutes.

With **OS-AID Share**, xDrip4iOS can give your readings to one of these apps on the same iPhone.

If you don't use any of these systems, you don't need this page.

!!! danger "These readings are used to give insulin"
    The other app will use the values from xDrip4iOS to **calculate your insulin**. A wrong value can lead to a wrong dose. xDrip4iOS is not a medical device. Only use this if you fully understand how your system works and you accept the risk.

## Can I use it?

Both apps must be built with the **same Apple Developer account**. This is a rule from Apple, because only apps from the same developer can share information directly on the iPhone.

| Your situation | Does it work? |
| --- | --- |
| You build xDrip4iOS **and** your AID app with your own account | **Yes** |
| Somebody invited you to their TestFlight for xDrip4iOS, but you build your AID app yourself | **No** |
| You can't see **OS-AID Share** in the settings | Your version was built without this feature |

If it doesn't work for you, your AID app may be able to read the glucose from Nightscout instead. Check its own documentation, because this way it depends on the internet.

## Set it up

1. Check that **Home** has a recent reading.
2. Open **Settings > Sharing and Services > OS-AID Share**.
3. Select your app.
4. In your AID app, choose xDrip4iOS as the CGM source.
5. Wait for the next reading. Compare **the value and the time** in both apps.

![OS-AID Share before a supported share type has been selected](../img/screenshots/ios/os-aid-share-disabled.png)

Don't let the system give insulin automatically until you have checked that several readings are the same in both apps.

If you select **Trio**, xDrip4iOS also sends information about the sensor, such as when it ends, its battery or if there is a lot of noise. A recent version of Trio can show it.

## Glucose Adjustments and shared values

If you use [Glucose Adjustments](../use/glucoseAdjustments.md), be careful:

- An **offset or curve** changes the value that your AID app receives.
- **Smooth Previous Readings** is only for the chart. It isn't sent.
- **Smooth Latest Reading** is **not** sent unless you allow it.

This means that the two apps can show slightly different values if you use smoothing. This is normal.

If you want them to be the same, you can enable **Share Smoothed Reading**. Please read the warning first. Smoothing can make a fast rise or fall arrive a little later, and your system will use this value to give insulin.

This option turns itself off if you change the app that you share with, the source of your glucose, or if you disable **Smooth Latest Reading**.

## Sensors that you can't share

| Source | Is it shared? |
| --- | --- |
| Libre 2 from outside Europe | **No**, in version 7.4.0. See [Gen 2 differences](../connect/libre2.md#gen-2-differences). |
| Medtrum Nano Pump, connected directly | **No**, because of concerns about the accuracy. You can't change this. |
| Medtrum EasyView, as a follower | **No** by default. You can enable **Share Medtrum Nano Pump CGM** after reading the warning. We would recommend that you leave it disabled. |

<a id="libre-2-gen-2-sensors"></a>
<a id="medtrum-sources"></a>

## See the status of your AID system

This is something different and it also works for followers. If your system sends its information to Nightscout, you can see it on **Home**. See [AID Type](nightscout.md#aid-type).

Select the status on **Home** to see details such as the pump battery, the insulin in the reservoir, the last recommendation and your basal profile. xDrip4iOS **only shows** this information. It never calculates or changes your insulin.

## If your AID app doesn't receive the readings

1. Does **Home** have a recent reading?
2. Is the correct app selected in **OS-AID Share**?
3. Is xDrip4iOS selected as the CGM source in the other app?
4. Were both apps built with the same Apple Developer account?
5. Is your sensor in the table above?
