# Install xDrip4iOS

xDrip4iOS is **not** in the App Store and there is **no open public TestFlight**. TestFlight is the Apple app that is used to install apps that are not in the App Store.

This means that you have three options.

| | TestFlight invitation | Browser build | Build with a Mac |
| --- | --- | --- | --- |
| What it is | Somebody that you trust builds the app and invites you | GitHub builds the app for you, from your web browser | You build the app yourself with Xcode |
| Needs a Mac | No | No | **Yes** |
| Needs a paid Apple Developer account | No | **Yes** | Recommended |
| Cost | Free | The Apple account, about 100 EUR or USD per year | The same, or free with important limits |
| Difficulty | Easy | Medium. There are many steps, but you only do them once. | Medium |
| How long the app works | 90 days for each build | 90 days, but it is built again automatically every month | 1 year, or **7 days** with a free account |

## Which one should I choose?

- Do you know somebody who has offered to invite you? Use [TestFlight](testflight.md).
- Do you have a Mac and like to do things yourself? [Build it from source](build.md).
- If **not**, use the [browser build](browserBuild.md). If you already build Loop, Trio or iAPS in this way, you have already done most of the work.

If you have a paid Apple Developer account, you can also help other people by inviting them to your own [Personal TestFlight](personalTestFlight.md).

!!! warning
    Only accept an invitation from somebody that you **trust**. They can change how the app works, and you depend on them for every update. Nobody should ask you to pay for xDrip4iOS.

## Which devices can I use?

- An iPhone or iPad with **iOS 16.2** or newer.
- For the Watch app, an Apple Watch **Series 4** or newer with **watchOS 10** or newer.

## Can I change from one option to another?

Yes, but be careful. An app that is built by a different person, or with a different identifier, is installed as a **separate app**. It will be empty and it will not know about your sensor.

1. Create a [backup](../use/dataManagement.md) in your current app.
2. Install the new one.
3. Restore the backup and connect your sensor.
4. Only delete the old app when everything works in the new one.

Never leave both apps connected to the same sensor, because they will take the connection from each other.

## After you install it

Continue with [Start here](../getting-started/index.md).
