# Personal TestFlight

In this page, we will go through how to share your own build of xDrip4iOS with your family or with other people who can't build it themselves.

You can invite up to **100 people**. It is a great way to help the community, because many people don't have a Mac or a paid Apple Developer account.

This is **not** the same as a public TestFlight. A public one needs a review by Apple, so please don't try to use it for this.

## Before you start

You will need:

- a paid Apple Developer account
- to have [built the app from source](build.md) and checked that it works on your own iPhone
- the e-mail address of the Apple Account of each person that you want to invite.

If you use the [browser build](browserBuild.md), your app is already in TestFlight. You can go directly to [Add internal testers](#add-internal-testers).

## Please think about this first

We don't like rules, but the people that you invite will depend on you. Many of them are looking after a child with diabetes. So before you start, please consider the following:

- **Don't charge anybody.** xDrip4iOS is made for free by people who don't even accept donations.
- **Keep your build up-to-date.** Each one stops working after **90 days**. If you forget, everybody loses their readings and alarms on the same day.
- **Don't stop suddenly.** If you can't continue, tell people early so that they have time to find another option.

## Archive and upload

1. Update the source code to the latest version.
2. Every upload needs a build number that is higher than the last one. If you are uploading the same version again, increase the build number first.
3. In Xcode, select **Any iOS Device (arm64)** as the device.
4. Select **Product > Archive** and wait.
5. In the window that opens, select **Distribute App** and then **App Store Connect**.
6. Follow the steps to upload it.
7. Wait until Apple has processed the build. This can take from a few minutes to an hour.

The options change from time to time. If something looks different, check the Apple page about [uploading builds](https://developer.apple.com/help/app-store-connect/manage-builds/upload-builds/).

!!! warning
    Make sure that you don't leave any of your own passwords or Nightscout details in the code.

## Add internal testers

1. Open [Users and Access](https://appstoreconnect.apple.com/access/users) in App Store Connect and invite the person. **Customer Support** is enough access.
2. Wait until they accept the e-mail.
3. Open your app in App Store Connect and select the **TestFlight** tab.
4. Create an internal testing group, or select the one that you have.
5. Add the build and the person to the group.
6. Ask them to follow [Install with TestFlight](testflight.md).

Check the Apple page about [internal testers](https://developer.apple.com/help/app-store-connect/test-a-beta-version/add-internal-testers/) if you have a problem.

## Publish an update

Repeat **Archive and upload** each time that there is a new version, or at least once every two months. Then add the new build to your group and tell people that it is ready.

It should only take about 20 minutes, but it will really help the people who depend on you.
