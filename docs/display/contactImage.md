# Contact Image

xDrip4iOS can create a contact on your iPhone with a picture that shows your current glucose. It sounds strange, but it has a very good use. Many Apple Watch faces only have a large space for a **contact**, so you can put your glucose there.

## Set it up

1. Open **Settings > Sharing and Services > Contact Image**.
2. Enable **Contact Image**.
3. When iOS asks you, allow **Full Access** to your contacts. If you only allow some of them, it will not work.
4. Choose the options that you like.
5. Open Apple's **Contacts** app and check that there is a new contact called **xDrip4iOS**.

![Contact Image is disabled in Settings](../img/screenshots/ios/contact-image-disabled.png)

| Option | What it does |
| --- | --- |
| **Trend** | Adds the trend arrow |
| **High Contrast** | Uses a simple black and white picture, which is easier to read on some watch faces |

xDrip4iOS only changes its own contact. It doesn't read the others or send them to anybody.

If you are a follower, **Keep-alive** must be enabled. See [Background updates](../connect/follower.md#background-updates).

## Add it to your Apple Watch

1. Hold your finger on the watch face and select **Edit**.
2. Swipe to the complications and select the place where you want it.
3. Choose **Contacts** and then **xDrip4iOS**.

If you tap on it, Apple's contact card will open and not xDrip4iOS. We can't change this.

!!! warning
    The picture does **not** show the time of the reading and Apple decides when it is copied to the Watch. It can be several minutes old and you will not be able to see it. If you are not sure, open the Watch app.

## If the image does not update

1. Does **Home** have a recent reading?
2. Open the contact on your iPhone. Is the picture correct there?
   - If **yes**, the iPhone hasn't copied it to the Watch yet. You have to wait.
   - If **not**, check that the app has **Full Access** to your contacts in your iPhone Settings.
3. If you are a follower, check **Keep-alive**.

## Privacy

If your contacts are synchronised with iCloud or another account, the picture will also appear on your other devices.
