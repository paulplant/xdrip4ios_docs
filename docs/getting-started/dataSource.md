# Choose a data source

The data source tells xDrip4iOS where it should get the glucose readings from. There are only two options, **Master** and **Follower**, and you can find them in **Settings > Data Source**.

![Master and Follower choices in Settings](../img/screenshots/ios/master-follower-choice.png)

## Which one do I need?

Ask yourself this question: **will this iPhone connect to the sensor by Bluetooth?**

- If **yes**, choose **Master**.
- If **not**, choose **Follower**.

| | Master | Follower |
| --- | --- | --- |
| Who uses it | Normally the person who wears the sensor | A parent, partner or care-giver, or a second device |
| Where the readings come from | The sensor, by Bluetooth | A service on the internet |
| Needs internet | No, except to set up some Libre sensors and to share readings | **Yes, always** |
| Must be close to the sensor | Yes, a few metres | No, it can be in another country |
| Can start or calibrate a sensor | Yes, if the sensor allows it | No |
| Extra battery use | Low | Higher, because the app must be kept awake |

## Some examples

- **"I wear a Dexcom G7 and I want better alarms."** Choose **Master**.
- **"My daughter wears a Libre 2 and I want to see her values at work."** Her iPhone is the **Master** and yours is the **Follower**. Her readings must be sent to a service, such as Nightscout.
- **"I wear a Dexcom G6 and I also want to see my values on my iPad."** Your iPhone is the **Master** and your iPad is the **Follower**.
- **"I use a Medtronic pump with CareLink."** Choose **Follower** and then CareLink, even though it is your own sensor.
- **"I use CamAPS with a Libre 3."** xDrip4iOS can't connect to that sensor at the same time. See [Using xDrip4iOS with CamAPS](../connect/camAPS.md).

## Use Master mode

After you choose **Master**, add your sensor in the **Devices** tab. See [Add a direct CGM device](../connect/cgm.md).

You can only have **one** sensor connected at a time.

## Use Follower mode

![Follower mode settings with Nightscout selected](../img/screenshots/ios/follower-mode-settings.png)

*In this example, Nightscout has been selected but it has not been set up yet.*

After you choose **Follower**:

1. Select **Data Source** and choose the service.
2. Select **Status** and enter the account or site details.
3. Leave **Pump & Treatments** set to **Automatic**, unless you don't want to see that information.
4. Choose the correct **Keep-alive** option.

![Follower services available in Data Source settings](../img/screenshots/ios/follower-service-choices.png)

**Keep-alive** decides if you will receive readings and alarms when your iPhone is locked, so please read [Background updates](../connect/follower.md#background-updates).

## Change from one to the other

You can change at any time, but be careful with a phone that is connected to a sensor.

If you change from **Master** to **Follower**, xDrip4iOS will stop the sensor in the app and disconnect it. Your history is not deleted. Your sensor device stays in the **Devices** tab, so you can connect it again if you go back to **Master**.

If you follow Dexcom Share, uploading to Dexcom Share is switched off, because otherwise the app would be sending the same readings back to where they came from.

## Don't use both for the same sensor

Some sensors can be used in both ways. For example, a Libre 3 can connect directly or be followed through LibreLinkUp. Choose **one**. If xDrip4iOS connects directly to a Libre 3, the Libre app no longer receives the readings, so LibreLinkUp will have nothing to show.
