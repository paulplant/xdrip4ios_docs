# Nightscout

**Nightscout** is a free, open-source website where you can store your glucose and your treatments. It is your own private site and you can open it from any device with a web browser.

You **don't** need Nightscout to use xDrip4iOS, but it is a great addition if you want to:

- share your readings with your family, in real time and with as many people as you like
- keep a copy of your history outside of your iPhone
- see your glucose on other devices, such as a [Garmin or Fitbit](../display/otherSmartwatches.md)
- see the status of Loop, Trio, iAPS or AAPS.

You must first create your own site. xDrip4iOS can't do this for you. Everything is explained at [nightscout.github.io](https://nightscout.github.io/).

If you want to **receive** the readings of another person, go to [Nightscout follower](../connect/nightscoutFollower.md).

## Configure the connection

1. Open **Settings > Sharing and Services > Nightscout**.
2. Enter the address of your site. It must start with `https://`.
3. Enter the **API secret** or a **token**.
4. Leave the port empty. You only need it if the person who installed your site has told you to use one.
5. Select **Test Connection**.

![Nightscout settings before an account URL or credentials are entered](../img/screenshots/ios/nightscout-settings.png)

### Should I use the API secret or a token?

- The **API secret** is the main password of your site. It allows everything.
- A **token** only allows what you choose, and you can delete it later without changing anything else.

Both of them work. A token is safer. If you use one to send readings and treatments, it needs permission to **write** them. You can create it in the **Admin Tools** of your site.

!!! warning
    **Never** share your API secret or a token in a screenshot or in a public message. Anybody who has them can change your data.

## Upload glucose

1. Check that **Home** has a recent reading.
2. Open **Settings > Data Source** and enable **Upload to Nightscout**.
3. Wait for the next reading.
4. Open your site and check that it is there, with the correct time.

!!! note
    **Test Connection** only checks that the app can access the site. It doesn't prove that the readings are being sent, so please check it on the site.

If you are a **follower** of a Nightscout site, do **not** send the readings back to the same site.

### Upload options

![Nightscout upload options for sensor start time and scheduling](../img/screenshots/ios/nightscout-upload-options.png)

- **Upload Sensor Start Time** adds the start of each sensor to Nightscout, so that you can see its age on the site.
- **Enable Schedule** lets you choose the hours when the readings are sent. Outside of these hours, **your followers will not see anything**.

![The default upload schedule with uploads on from midnight](../img/screenshots/ios/nightscout-schedule.png)

One reading is sent every **5 minutes**, even if your sensor has one every minute. If you want to send all of them, enable **Frequent Nightscout Uploads** in [Advanced Settings](../use/advancedSettings.md). Your site will need more space, so most people should leave it off.

If there is no internet, the readings are kept on your iPhone and sent later.

If you use [Glucose Adjustments](../use/glucoseAdjustments.md#apply-the-changes), the adjusted values are the ones that are sent.

## Treatments

Treatments go in **both** directions. If you add, change or delete a treatment in xDrip4iOS, the same is done in Nightscout, and the other way round.

This is great for a family, because everybody can see the same information. But it also means that you should agree who is going to write them down. If two people add the same meal, it will be counted twice.

## AID Type

An **AID** system controls an insulin pump automatically. If you use one that sends its information to Nightscout, you can also see it in xDrip4iOS.

| You use... | Select |
| --- | --- |
| Loop | **Loop** |
| Trio, iAPS, AAPS or OpenAPS | **OpenAPS/Trio/iAPS/AAPS** |
| None of these | **None** |

This only changes what you see. It doesn't change your insulin.

If you can't see this option, check that **Pump & Treatments** in **Settings > Data Source** isn't set to CareLink or None.

## Upload from Apple Watch

If you use Direct to Watch, your Apple Watch can also send the readings when you don't have your iPhone with you. See [Direct to Watch](../display/directToWatch.md#upload-watch-readings-to-cloud-services).

## Import Nightscout history

If you already have a Nightscout site, you can bring your history into xDrip4iOS. This is useful after you install the app for the first time, because your [Statistics](../use/statistics.md) will be ready straight away.

1. Open **Settings > Data Management > Import Data > Nightscout**.
2. Choose what you want to import and for how many days.
3. Keep xDrip4iOS **open** until it finishes. It can take several minutes.

If it stops in the middle, open the same screen and select **Resume Import**. Nothing will be duplicated.

**Device Status** is the history of your AID system. Include it if you want to see it in your charts and reports.

You can't import more days than you have selected in [Data Retention](../use/dataManagement.md#data-retention). The default is 90 days.

## If it doesn't work

- Does the address start with `https://`? Can you open it in Safari?
- Copy and paste the API secret or token instead of typing it. An extra space at the end is enough to make it fail.
- If you see an error about permissions, your token probably can only read. Create a new one.
- If you see **every reading twice**, another app is also sending them. Choose only one.
