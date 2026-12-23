# Medtrum EasyView follower

In this page, we will go through how to follow a person who uses a Medtrum sensor. The readings are downloaded from **EasyView**, which is the Medtrum service on the internet.

If you wear the sensor yourself and you have the Medtrum Nano **Pump**, you can also [connect to it directly](medtrum.md).

## Before you configure it

- The Medtrum app of the person who wears the sensor must be sending the readings to EasyView.
- You will need a Medtrum account. It can be the account of the **patient**, or your own **care-giver** account.
- If you use a care-giver account, it must already be connected to the person that you want to follow.

Check in the Medtrum app or in EasyView that you can see a recent reading. If **not**, fix this first.

## Configure

1. Open **Settings > Data Source**, select **Follower** and then `Medtrum EasyView`.
2. Select **Status**.
3. In **Account**, enter the e-mail address and password.
4. Select **Log In**.
5. If you use a care-giver account with more than one person, choose the correct one in **Profile**.
6. Go to **Home** and check that there is a recent reading.
7. Check that **Keep-alive** is set to **Normal**. See [Background updates](follower.md#background-updates).

![Blank Medtrum EasyView follower settings](../img/screenshots/ios/medtrum-easyview-setup.png)

**Alias** is only a name that you will see in the app. You can write whatever you like.

xDrip4iOS checks once every **minute** if there is a new reading.

## If login or readings fail

| Problem | What to do |
| --- | --- |
| The login fails | Check the e-mail address and password. xDrip4iOS stops trying after a wrong password until you enter the correct one. |
| You see the wrong person, or nobody | Open **Profile** and choose the person again. |
| The readings are old | Check EasyView. If they are also old there, the phone of the other person isn't sending them. |
| The list of people doesn't load | Wait for some time and try again. The app will use the list that it had before. |

See [Follower and service problems](../troubleshoot/follower.md) for more help.

## OS-AID sharing

By default, xDrip4iOS does not share Medtrum readings with Loop, iAPS or Trio because of concerns about the accuracy.

As an EasyView follower, you can enable **Share Medtrum Nano Pump CGM** in **Settings > Sharing and Services > OS-AID Share**. You will see a warning first. **Please read it.** These readings would be used to give insulin, so leave this disabled unless you fully understand the risk.
