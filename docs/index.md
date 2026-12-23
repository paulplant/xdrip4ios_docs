# xDrip4iOS user guide

**xDrip4iOS** is a free, open-source app that shows your glucose values on your iPhone or iPad in real time. It works with many of the common glucose sensors, also known as CGM systems (Continuous Glucose Monitoring).

You can use it in two ways:

- As a **Master**. The app connects to your own sensor by Bluetooth. This is how most people with diabetes use it.
- As a **Follower**. The app downloads the readings of another person from the internet. This is a great way for parents, partners and care-givers to keep an eye on somebody.

Once your readings are arriving, you can also have alarms, charts, statistics, widgets and an Apple Watch app. You can share the readings with Nightscout, Apple Health and other services if you want to.

!!! warning "Important safety information"
    Before using xDrip4iOS, please understand the following:

    - It is an open-source community project. It is **not** supported by any company, including the makers of your sensor.
    - It is **not** a medical device and it has not been approved for treatment decisions.
    - Never use it as your only source of glucose information. If a value is old, missing or doesn't match how you feel, check it with a blood glucose meter.

    **You take full responsibility for using this app and you do so at your own risk.**

!!! note "For xDrip+ users"
    xDrip4iOS is not related to the **xDrip+** app for Android. The instructions here are only for iPhone, iPad and Apple Watch.

## What do I need?

- An iPhone or iPad with **iOS 16.2** or newer.
- As a **Master**, a sensor from the list below.
- As a **Follower**, an internet connection and access to the readings of the other person.
- If you want to use an Apple Watch, it must be a **Series 4 or newer** with **watchOS 10** or newer.

That's it. You don't need an account with us, and you don't need Nightscout.

xDrip4iOS is **not** in the App Store. See [Install xDrip4iOS](install/install.md) for the different ways to install it.

## Compatible sensors

The region where you bought your sensor is important, so please check this **before** you buy anything.

| Your sensor | Connect directly (Master) | Follow through the internet (Follower) |
| --- | --- | --- |
| [Dexcom G6 and ONE](connect/dexcomG5G6One.md) | **Yes** | Yes, with Dexcom Share if the Dexcom app offers sharing |
| [Dexcom G7, ONE+ and Stelo](connect/dexcomG7OnePlusStelo.md) | **Yes** | Yes, with Dexcom Share if the Dexcom app offers sharing |
| [Libre 2 and Libre 2 Plus](connect/libre2.md) from Europe | **Yes** | Yes, with LibreLinkUp |
| [Libre 2 and Libre 2 Plus](connect/libre2.md) from the United States, Canada, Australia and Latin America | **Yes**, but with [some limits](connect/libre2.md#gen-2-differences) | Yes, with LibreLinkUp |
| [Libre 3 and Libre 3 Plus](connect/libre3.md) | **Yes**, experimental | Yes, with LibreLinkUp |
| [Libre with a MiaoMiao or Bubble transmitter](connect/libreTransmitters.md) | **Yes**, depending on the sensor and the transmitter firmware | No |
| [Medtrum TouchCare Nano](connect/medtrum.md) | **Yes**, through the Nano Pump and the EasyPatch app | Yes, with Medtrum EasyView |
| Medtronic with CareLink | No | Yes, with [CareLink](connect/careLink.md) |
| Dexcom G4, Eversense and GlucoMen | No | Only if the readings are already in Nightscout |

Any system can be followed if its readings are already in [Nightscout](connect/nightscoutFollower.md).

See [Supported systems](reference/supportedSystems.md) for all of the details.

If you use **CamAPS**, read [Using xDrip4iOS with CamAPS](connect/camAPS.md) first. It works with Dexcom sensors, but not with Libre sensors.

## Where do I start?

| If you want to... | Go to... |
| --- | --- |
| Install the app | [Install xDrip4iOS](install/install.md) |
| Set it up for the first time | [Start here](getting-started/index.md) |
| Connect your own sensor | [Add a direct CGM device](connect/cgm.md) |
| Follow another person | [Follower mode](connect/follower.md) |
| Set up your alarms | [Alerts and Notifications](use/alertsAndNotifications.md) |
| See your glucose on your Apple Watch | [Apple Watch](display/appleWatch.md) |
| Move to a new iPhone | [Data Management](use/dataManagement.md) |
| Fix a problem with your readings | [No readings or disconnections](troubleshoot/connectionProblems.md) |
| Understand a word that you don't know | [Glossary](reference/glossary.md) |

If you are already in the app, select the help button on any screen to open the correct page of this guide. If your iPhone is not in English, the page can be translated for you automatically. The translation is done by Google, so some words might be different from the ones that you see in the app.

## Is my data private?

Your readings, treatments and settings are stored **on your own device**. xDrip4iOS only sends them to another service if you enable it, such as Nightscout, Dexcom Share or Apple Health.

If you delete the app, you also delete this information. Create a [backup](use/dataManagement.md) if you want to keep it.

## Where can I get help?

Start with the [Troubleshooting index](troubleshoot/index.md), as it has the answer to most of the common problems.

If you still need help, the official public group is **xDrip4iOS** on [Facebook](https://www.facebook.com/groups/853994615056838). Please read [How to ask for help](troubleshoot/reportingIssues.md) first, because we can help you much faster if you give us the correct information.

Please **do not** send e-mails or private messages to the developers to ask for personal help.
