# Calendar Share

Calendar Share writes your glucose readings into a calendar on your iPhone. You can use it for two things:

- To let another person follow you **without any extra account or website**. They use xDrip4iOS as a [Shared Calendar follower](../connect/sharedCalendar.md).
- To see your glucose on your Apple Watch with Apple's own **Calendar** complication. A *complication* is one of the small items on the watch face.

It works with all of the releases of the app, including xDrip4iOS and Zukka.

## Prepare a calendar

!!! warning
    Always create a **new** calendar just for this. Don't use your personal calendar, because it would fill up with glucose values and the people that you share it with would see your appointments.

1. Open Apple's **Calendar** app and select **Calendars** at the bottom of the screen.
2. Select **Add Calendar** and give it a name, for example "Glucose". Choose your **iCloud** account.
3. If you want somebody to follow you, share the calendar with them from the same screen.
4. Ask them to accept the invitation.

We would recommend iCloud because it is very reliable for this. If you only want to use the Watch complication, you don't have to share it with anybody.

## Set it up

1. Open **Settings > Sharing and Services > Calendar Share**.
2. Enable **Calendar Share**.
3. When iOS asks you, allow **Full Access** to your calendars.
4. In **Calendar To Use**, choose the new calendar.
5. In **Alias**, write the name of the person with the sensor. The followers will see it.
6. Wait for a new reading and check that **Last Value** has changed.

![Calendar Share before it is enabled or a shared calendar is selected](../img/screenshots/ios/calendar-share-disabled.png)

## Options

| Option | What it does | What we recommend |
| --- | --- | --- |
| **Include History** | Adds the recent readings to each event, so that followers can fill a short gap | The shortest time that works well |
| **Event Interval** | How often a new event is created | 5 minutes if somebody follows you |
| The text of the event | You can include the trend, the change, the unit and a symbol for the range | Whatever you like. The preview shows you the result. |

## Use it on your Apple Watch

Add Apple's **Calendar** complication to your watch face, and check in the Watch app that the new calendar is selected.

Apple decides when this complication is updated, so the value can be old. Always look at the time of the event. If you want to see the other options, go to [Apple Watch](../display/appleWatch.md).

## If it doesn't work

- Does **Home** have a recent reading?
- Does the app have **Full Access**? Check it in your iPhone **Settings > Apps > xDrip4iOS > Calendars**.
- Do you follow somebody with **Shared Calendar** on this iPhone? In this case, you can't use Calendar Share at the same time.
- **Do you use a Libre 2 from outside Europe?** In version 7.4.0, these readings are not sent to the calendar. See [Gen 2 differences](../connect/libre2.md#gen-2-differences).

## Privacy

Everybody who can see the calendar can see your glucose. Your readings can also appear on your other devices, such as your Mac. To stop sharing with a person, remove them from the calendar in Apple's Calendar app.
