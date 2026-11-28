# Install xDrip4iOS

xDrip4iOS is not distributed through the public Apple App Store. Install it from a trusted TestFlight invitation or build and sign it yourself.

Choose the route you can maintain. If you already have an invitation from a publisher you trust, use **TestFlight**. If you need your own build, choose a browser or Mac build based on the Apple account and equipment available to you. After installation, all routes continue with the same [first-time setup](../getting-started/firstSetup.md).

![Data Source settings with Master and Follower choices](../img/screenshots/ios/master-follower-choice.png)

*After installation, choose whether xDrip4iOS will connect to a CGM or receive readings from an online follower.*

## TestFlight invitation

A TestFlight build is signed and managed by the person or team that publishes it. Invitations, available places, build expiry, and update timing are controlled by that publisher.

Continue with [TestFlight](testflight.md) if you already have an invitation.

## Browser build with Fastlane

A browser build uses GitHub Actions and Fastlane to build xDrip4iOS and upload it to your own App Store Connect account. It requires a paid Apple Developer Program membership but does not require a Mac.

Continue with [Browser build with Fastlane](browserBuild.md).

## Build from source

Building requires a Mac, a compatible Xcode version, an Apple ID, and the ability to configure unique signing identifiers. A free Apple developer account can install a development build for a limited signing period. A paid Apple Developer Program membership provides longer-lived signing and TestFlight capabilities.

Continue with [Build from source](build.md).

## Personal TestFlight

A paid Apple Developer Program member can archive a personally configured build and invite selected testers through App Store Connect. The publisher becomes responsible for signing, updates, and access to that build.

Continue with [Personal TestFlight](personalTestFlight.md).

!!! tip
    Keep the same trusted publisher and app identifier when updating. Installing a differently signed or differently identified app may create a separate copy instead of updating your current data.

!!! warning
    Only install xDrip4iOS from a publisher you trust. A custom build can change behaviour, data sharing, and available follower sources.
