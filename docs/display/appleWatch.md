# Apple Watch

xDrip4iOS offers several ways to show glucose information on Apple Watch. They do not all update in the same way.

- **xDrip4iOS Watch app:** Requests current data from xDrip4iOS on the paired iPhone.
- **xDrip4iOS complication:** Receives background updates from the iPhone through the xDrip4iOS Watch app.
- **Contact Image complication:** Uses the image of the xDrip4iOS contact stored on the iPhone.
- **Calendar complication:** Uses the latest event in the calendar selected in xDrip4iOS.
- **Direct to Watch:** Uses a separate Bluetooth connection to receive readings from supported Dexcom devices, then syncs them with the iPhone.

The Watch app and xDrip4iOS complications require the xDrip4iOS Watch app to be installed. The Contact Image and Calendar options use standard Apple complications.

!!! tip
    Start by choosing **where the Watch gets its reading**. The ordinary Watch app and complications depend on the iPhone. [Direct to Watch](directToWatch.md) adds a separate CGM connection for supported Dexcom devices. A displayed value can be old in either case, so compare its timestamp with Home.

On supported systems, Apple Watch can also show the xDrip4iOS Live Activity in the Smart Stack. Apple uses the same compact layout for the Smart Stack and CarPlay. The **CarPlay > Style** choice under **Settings > Alerts and Notifications > Notifications** can therefore change both displays. See [CarPlay style](widgetsLiveActivities.md#carplay-style).

## xDrip4iOS Watch app

Install xDrip4iOS from the Watch app on the paired iPhone if automatic app installation is disabled.

The Watch app has three views:

- a chart with the current glucose, trend, reading age, data source, sensor information, sensor noise status, and pump or AID information when available
- the same chart with the recent Ambulatory Glucose Profile shown in the background
- a large glucose value with the change, trend, range indicator, and reading age.

When a Direct to Watch connection is configured and available, a fourth page shows its collection status and controls. See [Direct to Watch](directToWatch.md).

The chart and large-number views also show a small Watch symbol when direct collection is configured. It reports Watch collection status, not the connection to the iPhone. Green means the latest reading is current. Orange means connecting, delayed, or suspended. Red means waiting for a reading or overdue. A grey, slashed Watch means collection is paused. Open **Direct to Watch** for the full status.

Swipe between the views. The Ambulatory Glucose Profile view compares the current trace with the usual pattern calculated from recent iPhone history. It becomes available after the Watch receives enough history from the iPhone.

![Apple Watch chart with live glucose history and the shaded Ambulatory Glucose Profile](../img/screenshots/watch/watch-home-agp-live.png)

*This real Watch capture shows a current trace against the stored profile bands. The shaded bands describe the usual pattern from recent history. They are context, not glucose targets. The glucose and therapy values are examples, not treatment advice.*

On either chart view, drag across the chart to change its time window. The choices are 2, 3, 4, 6, 9, and 12 hours. Both chart views use the same selected window.

While the Watch app is open, it repeatedly asks the paired iPhone for current data. Double-tap the glucose information to request another update.

The normal Watch app receives its data from the paired iPhone. The iPhone must receive the reading first unless [Direct to Watch](directToWatch.md) is configured for a supported Dexcom device.

![Apple Watch home screen with a live glucose reading, recent chart, therapy summary, and active Watch collection](../img/screenshots/watch/watch-home-reading-live.png)

*This real Watch capture shows 130 mg/dL, a level trend arrow, a 4 mg/dL change, IOB of 4.2 U, COB of 16 g, and an Anubis G6 sensor. These values are examples, not targets or treatment advice.*

The green Watch symbol beside **Anubis G6** means the Watch's latest reading is current. A slashed grey Watch symbol means collection is paused. The [Direct to Watch page](directToWatch.md) explains the status in more detail.

Check the reading age before relying on the displayed value. **0 mins ago** at the bottom is the age of the glucose reading. The **3m** beside IOB and COB is the time since the last reported therapy activity. The arrow shows the glucose trend, and **-4 mg/dL** is the change from the previous reading. If the reading age keeps increasing, open Home on the iPhone and check its reading time and connection status.

!!! note "Example readings"
    The glucose and therapy values in this screenshot are examples. They are not targets or treatment advice.

![Apple Watch app with a blank chart and Waiting status, without the yellow warning](../img/screenshots/watch/home-no-data.png)

*A blank chart with **Waiting** does not always mean there is a connection problem. Check the iPhone if the Watch continues to wait or the reading age increases.*

![Apple Watch app with no glucose value, showing Open iOS App and Waiting](../img/screenshots/watch/home-no-data-open-ios-app.png)

*The yellow warning and **Open iOS App** message mean the Watch has no reading to display. Open xDrip4iOS on the iPhone and check that its data source is connected and receiving readings. **Waiting** alone can be normal between updates. This screenshot was captured from the Watch simulator without a CGM source, so it shows the empty-data state rather than a glucose result.*

The Watch can also retain chart history when its latest reading is too old to show as current. In that case, check the reading age and the Home screen on the iPhone.

![Watch chart with generated history and no current glucose value because the latest reading is 12 hours old](../img/screenshots/watch/home-chart-preview-synthetic.png)

*This Xcode SwiftUI preview uses generated chart points, not live sensor data. It shows the stale-reading layout: the glucose value is hidden while the chart remains visible and the age reads **12h ago**. xDrip4iOS hides a Watch glucose value when its reading is more than 20 minutes old.*

### Large-number view

Swipe to the large-number view to see the glucose value, change, trend arrow, range indicator, and reading age without the chart. Double-tap the glucose information to request an update from the iPhone.

![Apple Watch large-number view with a live glucose reading, change, trend, range indicator, and reading age](../img/screenshots/watch/watch-large-number-live.png)

*This real Watch capture shows a glucose reading of 130 mg/dL, its change and trend, and its position on the configured glucose range bar. The green Watch icon means Direct to Watch is active. Values are examples, not targets or treatment advice.*

![Apple Watch large-number view with the glucose hidden because its preview reading is 12 hours old](../img/screenshots/watch/big-number-stale-preview-synthetic.png)

*This Xcode SwiftUI preview uses generated data and is not a current sensor reading. It shows how the large-number view looks when the latest reading is stale. The value is hidden and the age is shown as **12h ago**.*

When sensor information is available, the Watch app uses the **Elapsed** or **Remaining** choice under **Settings > General > Home Screen > Sensor Lifetime** on the iPhone. A coloured dot beside the data source can show the current sensor noise status.

When available, the therapy area shows insulin on board and carbohydrates on board. The values can come from an AID source or can be estimated from treatments recorded on the iPhone.

It can also show the age of the latest activity and the current Loop, CareLink pump, or CareLink SmartGuard state. The state can be active, checking, suspended, disconnected, or old. A CareLink account can provide IOB without reporting a pump. CareLink does not provide a changing COB value, but xDrip4iOS can estimate COB from recorded carbohydrate treatments when the selected treatment source allows it.

## xDrip4iOS Watch complications

xDrip4iOS supplies inline, circular, rectangular, and corner complications. The available shapes depend on the selected watch face. Add an xDrip4iOS complication through the watch-face editor.

These complications can show:

- the current glucose and trend
- the change from the previous reading
- a glucose-range indicator
- the reading time
- a small chart on the rectangular complication.

Selecting an xDrip4iOS complication opens the xDrip4iOS Watch app.

In Follower mode, a complication shows a warning when **Keep-alive** is **Disabled**. The circular complication uses a warning triangle. Other supported layouts show a warning symbol or **Keep-alive disabled**. The old glucose value is hidden so that it is not mistaken for a current reading. Open the iPhone app and select a background update method to restore normal complication display.

### Why complication updates can be delayed

Apple does not allow a third-party complication to run continuously. [watchOS gives each active complication a limited update allowance](https://developer.apple.com/documentation/widgetkit/keeping-a-widget-up-to-date/). The allowance depends on whether the complication is visible and how the Watch is being used. Battery state and the connection between the iPhone and Watch can also affect delivery.

[Apple currently allows up to 50 priority complication updates from the iPhone each day](https://developer.apple.com/documentation/watchconnectivity/wcsession/remainingcomplicationuserinfotransfers) when the complication is on the active watch face. If it is not on the active face, this allowance is not available. When the allowance has been used, further information can still use normal background delivery, but it may arrive later.

xDrip4iOS uses the available update methods as follows:

- When the Watch app is open, it requests current data directly from the iPhone.
- When the Watch app is closed, the iPhone sends new data in the background.
- When an xDrip4iOS complication is active, the app requests a priority complication update about every 17 minutes when possible.
- Updates between those requests use normal background delivery.
- After new data reaches the Watch, xDrip4iOS asks watchOS to redraw the complication.

A request does not force an immediate update. Apple makes the final decision about when the information is transferred and when the complication is redrawn. This is why the Watch app can show a newer reading than the complication on the watch face.

## Contact Image complication

This option does not use an xDrip4iOS complication. It uses Apple's Contacts complication.

Enable **Settings > Sharing and Services > Contact Image** in xDrip4iOS. The app creates a contact named xDrip4iOS and updates its image with the latest glucose value. You can include the trend and use a high-contrast image. See [Contact Image](contactImage.md) for the full setup.

Add Apple's Contacts complication to the watch face and select the xDrip4iOS contact. Apple controls when the changed contact image is copied to the Watch, so the image can update later than the xDrip4iOS Watch app.

Full Contacts access is required. In Follower mode, **Keep-alive** cannot be Disabled because xDrip4iOS needs background updates to create a current image.

## Calendar complication

This option uses Apple's Calendar complication. It does not use an xDrip4iOS complication.

Enable **Settings > Sharing and Services > Calendar Share**. Select a dedicated calendar and choose whether the event includes the trend, change, unit, and glucose-range indicator. The Event Interval controls how often xDrip4iOS creates a new event when current readings are available. See [Calendar Share](../services/calendarShare.md) for the full setup.

Add Apple's Calendar complication to the watch face and make sure the selected calendar is visible on the Watch. Apple controls Calendar syncing and the complication display, so the event can update later than the reading on the iPhone.

Use a dedicated calendar for xDrip4iOS. This keeps glucose events separate from personal appointments and makes the correct calendar easier to select on the Watch.

## Which option should I use?

- Open the xDrip4iOS Watch app when you want the newest available reading and chart.
- Use Direct to Watch with a supported Dexcom device when the Watch must collect readings while the iPhone is away.
- Use an xDrip4iOS complication for the closest connection to the Watch app and a tap that opens xDrip4iOS.
- Use Contact Image when you prefer Apple's Contacts complication or a watch face that supports it.
- Use Calendar when you already use a calendar complication and want a configurable text display.

You can enable more than one option. Always compare the reading time because each option updates separately.

## If the Watch value is old

1. Confirm that **Home** on the iPhone shows a current reading.
2. Open xDrip4iOS on the Watch.
3. Double-tap the glucose information to request an update.
4. Confirm that the Watch is connected to its paired iPhone.
5. For an xDrip4iOS complication, confirm that it is on the active watch face.
6. For Contact Image or Calendar, confirm the related iPhone permission and Apple complication selection.
7. For Direct to Watch, open its screen on Apple Watch and check the collection and connection status.

Remove and add a complication again only when it is missing or its layout is incorrect. Re-adding it does not remove Apple's update limits.

!!! warning
    A Watch value can be older than the iPhone value. Always check the reading time before using it.
