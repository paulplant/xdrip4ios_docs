# Permissions and background operation

xDrip4iOS requests permissions only when a related feature needs them. iOS can change or revoke permissions later.

If one feature stops working after setup, check its permission here before deleting a device or account. After changing an iOS permission, reopen the affected xDrip4iOS screen and check whether a new reading or update arrives.

## Bluetooth

Bluetooth permission is required for direct CGM, heartbeat, and M5Stack devices. In iOS, open **Settings > Privacy & Security > Bluetooth** and confirm that xDrip4iOS is enabled.

When permission is denied or restricted, the affected device screen shows a Bluetooth permission warning instead of normal connection controls. Return to the screen after changing the iOS setting.

Keep Bluetooth enabled. A direct CGM connection can fail if the device is connected to the maximum number of phones or receivers that it supports.

## Notifications

Notification permission is required for reading notifications and xDrip4iOS alerts. On recent iOS versions, open **Settings > Apps > xDrip4iOS > Notifications**. On some versions, open **Settings > Notifications > xDrip4iOS** instead. Select **Allow Notifications**, then choose the notification locations you need.

![iOS app settings for xDrip4iO5, with Notifications off and Live Activities on](../img/screenshots/ios/ios-app-settings-permissions.png)

The screenshot shows the current simulator settings. Notifications are off in this example. This is not a recommended setting for everyone.

## NFC

Libre 2, Libre 2 Plus, Libre 3, and Libre 3 Plus direct connection requires an NFC scan during setup. Hold the top of the iPhone close to the sensor and keep it still until the scan finishes.

## Apple Health, Calendar, and Contacts

These permissions are requested only when the related feature is enabled. Denying one does not stop the main glucose display. It only stops that feature.

Calendar Share and Shared Calendar follower mode require Full Calendar access. Both features also need internet access so the shared calendar can sync between users. A shared iCloud calendar is recommended because it has been proven to be very reliable for this function.

## Battery and app termination

Do not routinely force-quit xDrip4iOS. A force-quit app cannot perform normal background work. Low Power Mode and Focus settings can also affect background updates and notifications.
