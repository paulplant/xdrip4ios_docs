# Apple Watch

There are several ways to see your glucose on your Apple Watch. In this page, we will go through all of them to help you choose.

You need an Apple Watch **Series 4 or newer** with **watchOS 10** or newer.

## Which option should I use?

| If you want to... | Use... | Works without the iPhone? |
| --- | --- | --- |
| See the newest value with a chart | The **xDrip4iOS Watch app** | No |
| See your glucose on the watch face | An **xDrip4iOS complication** | No |
| Receive the readings when you leave your iPhone at home | [**Direct to Watch**](directToWatch.md) | **Yes**, with some sensors |
| Use a watch face that only accepts Apple's complications | [**Contact Image**](contactImage.md) or [**Calendar**](../services/calendarShare.md) | No |

A *complication* is one of the small items on the watch face, such as the weather or the date.

You can use several of them at the same time. For most people, the Watch app and one complication are enough.

!!! warning "Always check the time of the reading"
    The value on your watch face is **often several minutes older** than the one on your iPhone. This is a limit from Apple and we can't change it. Never make a decision about your treatment without checking how old the value is.

## Install the Watch app

It is normally installed by itself. If you can't find it, open the **Watch** app on your iPhone, scroll down to **xDrip4iOS** and select **Install**.

You don't have to set up anything on the Watch. It uses the settings of your iPhone.

## xDrip4iOS Watch app

Swipe to change between the views:

1. A **chart** with your current glucose, the trend and the age of the reading.
2. The same chart, with your usual pattern in the background.
3. Just the **glucose** in large numbers.
4. **Direct to Watch**, only if you have set it up.

![Apple Watch home screen with a live glucose reading, recent chart, therapy summary, and active Watch collection](../img/screenshots/watch/watch-home-reading-live.png)

In this example, the glucose is 130 mg/dL and stable, and it has changed by 4 mg/dL since the previous reading. At the bottom you can see how old the reading is. The **3m** next to the IOB and COB is the time since the last treatment, so don't confuse the two.

### What can I do with it?

- **Change the time of the chart:** swipe left or right on the chart. You can see from 2 to 12 hours.
- **Ask for a new reading:** tap twice on the glucose.
- **See your usual pattern:** go to the second view. The shaded areas show how your glucose normally is at this time of the day, based on your recent history. It needs some days of history to work.

![Apple Watch chart with live glucose history and the shaded Ambulatory Glucose Profile](../img/screenshots/watch/watch-home-agp-live.png)

![Apple Watch large-number view with a live glucose reading, change, trend, range indicator, and reading age](../img/screenshots/watch/watch-large-number-live.png)

If you have this information on your iPhone, you will also see your active insulin and carbs, the sensor and the status of your pump or AID system.

### Why has the value disappeared?

If the last reading is more than **20 minutes** old, the Watch hides it. This is done on purpose, so that you don't think that an old value is your current one. You will still see the chart.

![Apple Watch large-number view with the glucose hidden because the reading is 12 hours old](../img/screenshots/watch/big-number-stale-preview-synthetic.png)

![Watch chart with the history visible but no current glucose, because the latest reading is 12 hours old](../img/screenshots/watch/home-chart-preview-synthetic.png)

**Waiting** means that the Watch is waiting for the iPhone. This is normal for a few seconds.

![Apple Watch app with a blank chart and Waiting status](../img/screenshots/watch/home-no-data.png)

If you see **Open iOS App**, the Watch doesn't have any reading. Open xDrip4iOS on your iPhone and check **Home**.

![Apple Watch app with no glucose value, showing Open iOS App and Waiting](../img/screenshots/watch/home-no-data-open-ios-app.png)

### The small Watch symbol

You will only see this if you use Direct to Watch:

- **Green**: the last reading of the Watch is recent.
- **Orange**: it is connecting or the reading is late.
- **Red**: there is no reading or it is too old.
- **Grey**: you have paused it.

## xDrip4iOS Watch complications

1. Hold your finger on the watch face and select **Edit**.
2. Swipe to the complications and select the place where you want it.
3. Find **xDrip4iOS** and choose the one that you like.

Depending on the watch face, it can show the glucose, the trend, the change, the time and a small chart. Tap on it to open the Watch app.

### Why complication updates can be delayed

This is the question that we get the most, so here is the explanation.

Apple does **not** let an app update a complication whenever it wants. This is to save battery. [Apple allows about 50 fast updates per day](https://developer.apple.com/documentation/watchconnectivity/wcsession/remainingcomplicationuserinfotransfers), and only if the complication is on the watch face that you are using. A sensor makes 288 readings per day, or even 1440 if it has one every minute.

So xDrip4iOS uses one of these fast updates about every **17 minutes**. Between them, it also sends the readings in the normal way, but the Watch decides when to show them.

If you need the newest value, **tap on the complication to open the Watch app**.

As a follower, you will see a warning if **Keep-alive** is **Disabled**, because the value would be old. See [Background updates](../connect/follower.md#background-updates).

## Contact Image complication

xDrip4iOS can create a contact with a picture that shows your glucose. You can then add this contact to your watch face with Apple's own **Contacts** complication.

See [Contact Image](contactImage.md) to set it up.

## Calendar complication

xDrip4iOS can write your glucose in a calendar. You can then see it with Apple's own **Calendar** complication.

See [Calendar Share](../services/calendarShare.md) to set it up.

## Smart Stack

If you use a Live Activity on your iPhone, you can also see it in the Smart Stack of your Watch by turning the Digital Crown. See [Widgets and Live Activities](widgetsLiveActivities.md#carplay-style).

## Alarms on the Watch

The alarms are created by your **iPhone**. If the iPhone is locked and you are wearing the Watch, iOS normally shows them on the Watch. This means that you could feel the vibration on your wrist and hear nothing on the iPhone.

Check this with a test alarm before you go to sleep.

The only alarms that the Watch creates by itself are the ones of [Direct to Watch](directToWatch.md).

## If the Watch value is old

1. Look at **Home** on your iPhone. Is it recent? If **not**, the problem isn't in the Watch. See [No readings or disconnections](../troubleshoot/connectionProblems.md).
2. Open the xDrip4iOS app on the Watch and tap twice on the glucose.
3. Is the Watch connected to the iPhone? Swipe up to see the Control Centre of the Watch.
4. If only the complication is old, wait. This is the limit from Apple.
5. If it is always old, restart the Watch and the iPhone.

Please don't remove the complication and add it again every time. It doesn't give you more updates.
