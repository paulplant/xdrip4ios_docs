# Dexcom Share

xDrip4iOS can send your readings to **Dexcom Share**. People who follow you with the **Dexcom Follow** app will then see them in the normal way.

This page is about **sending** your readings. If you want to **receive** the readings of another person, go to [Dexcom Share follower](../connect/dexcomShareFollower.md).

## Do I need this?

| Your situation | Do you need it? |
| --- | --- |
| You use a Dexcom in **Coexistence Mode** together with the Dexcom app | **No**. The Dexcom app already does it. |
| You use a Dexcom in **Primary Mode** and your family uses Dexcom Follow | **Yes** |
| You use a Libre or another sensor | It is possible, but [Nightscout](nightscout.md) or [Calendar Share](calendarShare.md) is normally easier |

!!! important "Never send the same readings twice"
    If the Dexcom app is already sending your readings, don't enable this.

## What you need

- A **Dexcom account**, with its username and password.
- At least one follower. If you don't have any, use the Dexcom app to invite somebody. It can even be yourself. Without this, Dexcom doesn't enable Share for your account.
- The **serial number of a Dexcom receiver** that is registered in your account.

### What is the receiver serial number?

Dexcom only accepts readings from a device that it knows. xDrip4iOS uses the serial number of a Dexcom receiver for this. The receiver doesn't have to be switched on or connected to your sensor.

You will find it on the back of the receiver. It is **not** the transmitter ID and it is **not** the pairing code of the sensor.

If you don't have a receiver, you can't use this feature. Use [Nightscout](nightscout.md) or [Calendar Share](calendarShare.md) instead.

## Configure upload

1. Open **Settings > Sharing and Services > Dexcom Share**.
2. Enable **Dexcom Share Upload**.
3. In **Account**, enter your username and password.
4. In **Connection**, choose the region. Select the United States only if your account was created there. If you are anywhere else, don't select it.
5. Enter the receiver serial number.
6. Select **Test Connection**.
7. Wait for the next reading and check that **Last successful upload** has changed.
8. Ask one of your followers if they can see it.

![Dexcom Share upload is off before setup, with no account details entered](../img/screenshots/ios/dexcom-share-disabled.png)

!!! note
    **Test Connection** only checks your username and password. The serial number is checked when the first reading is sent, so don't stop at step 6.

## Upload schedule

If you only want to share at certain times, turn on **Enable Schedule** and choose the hours. For example, a teenager might want to share only during the night.

Outside of these hours, xDrip4iOS still works normally on your iPhone, but **your followers will not see anything and they will not receive any alarms**. Please tell them.

## What isn't uploaded

- Your data is not sent to **Dexcom Clarity**. Only the Dexcom app can do this. You can create your own [PDF report](../use/statistics.md) instead.
- In version 7.4.0, the readings of a **Libre 2 from outside Europe** are not sent. See [Gen 2 differences](../connect/libre2.md#gen-2-differences).

## Upload from Apple Watch

If you use Direct to Watch, your Apple Watch can also send the readings when you don't have your iPhone with you. Set it up on the iPhone first. See [Direct to Watch](../display/directToWatch.md#upload-watch-readings-to-cloud-services).

## If readings do not appear

| What you see | What to do |
| --- | --- |
| The login fails | Check the username, the password and the region. |
| The receiver is not assigned to your account | Register the receiver in your account with the official Dexcom app. |
| **Paused by schedule** | You are outside of the hours that you selected. |
| The login is correct, but **Last successful upload** doesn't change | Check the serial number and that **Home** has a new reading. |
| Your followers can't see anything | Check in the Dexcom app that they are still your followers. |

## Follower conflict

If you use Dexcom Share as your **follower** source, you can't upload to it at the same time. xDrip4iOS will switch it off.
