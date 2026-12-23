# Build from source

In this page, we will go through how to build xDrip4iOS on your own Mac and install it on your iPhone.

You don't need to know how to program. You do need to follow the steps in order and be comfortable with copying some commands.

The public name of the app is **xDrip4iOS**, but the name of the project in GitHub is **xdripswift**. You will see both names.

## What you need

- A Mac with a version of macOS that can run a recent version of Xcode. The project is currently configured for **Xcode 26**.
- **Xcode**, which is free in the Mac App Store. It is very big, so download it the day before.
- An iPhone with iOS 16.2 or newer, or an iPad with iPadOS 16.2 or newer.
- A cable to connect your iPhone to your Mac.
- An Apple Developer account.

### Do I need to pay for the Apple Developer account?

We would recommend it. It costs about 100 EUR or USD per year and the app will work for one year each time that you build it.

With a free account, you must build the app again **every 7 days**. If you forget, it stops working. Some features, such as NFC and Apple Health, are not available with a free account, so you could not connect a Libre 2 or a Libre 3. It's really not worth it.

More information at [Apple Developer](https://developer.apple.com/programs/).

## Get the source

Open the **Terminal** app on your Mac and run these commands one by one:

```text
cd ~/Documents
git clone --branch=master https://github.com/JohanDegraeve/xdripswift
cd xdripswift
```

If your Mac asks you to install the command line tools, accept and then repeat the command.

You will now have a folder called `xdripswift` in your **Documents** folder.

Always use the `master` branch. The `develop` branch is where we test new things, so it might have errors.

## Create the override configuration

This small file tells Xcode who you are. It is not replaced when you update the app, so you only have to do this once.

1. Find your **Team ID** in the [Membership details](https://developer.apple.com/account#MembershipDetailsCard) of your Apple Developer account. It has 10 letters and numbers.
2. In **Terminal**, run this command. Replace `ABCDE12345` with **your** Team ID:

```text
echo "XDRIP_DEVELOPMENT_TEAM = ABCDE12345" > xDripConfigOverride.xcconfig
```

That's it. Xcode will use your Team ID to create all of the other identifiers for you.

### Other options

You can open the file in TextEdit and add more lines. Most people don't need this.

| Line | What it does |
| --- | --- |
| `MAIN_APP_DISPLAY_NAME = My xDrip` | Changes the name that you see under the icon |
| `DISABLE_LOOP_SHARE = YES` | Hides **OS-AID Share** and stops the app from sharing readings with Loop, iAPS or Trio |

!!! warning
    Do not change the `MAIN_APP_BUNDLE_IDENTIFIER` if you already use the app. It would be installed as a new, empty app.

## Build and install

1. In **Terminal**, inside the `xdripswift` folder, run this command to open the project:

```text
xed .
```

2. If you prefer to use Finder, open `xdrip.xcworkspace`. **Do not** open `xdrip.xcodeproj`, because it will not work.
3. Wait until Xcode has finished downloading the packages.
4. Open **Xcode > Settings > Accounts** and check that your Apple Account is there.
5. Connect your iPhone to the Mac, unlock it and select **Trust**.
6. At the top of the Xcode window, select your iPhone. Choose the **real** device and not one of the simulators.
7. Select **Product > Run**.

The first time will take several minutes.

If your iPhone asks for it, enable **Developer Mode** in **Settings > Privacy & Security** and restart it.

When the app opens, continue with [Start here](../getting-started/index.md).

## Update a source build

We would always recommend that you use the latest version. Apart from new features, we often include important fixes.

1. Create a [backup](../use/dataManagement.md) in the app.
2. Close Xcode.
3. In **Terminal**, run:

```text
cd ~/Documents/xdripswift
git pull
xed .
```

4. Select your iPhone and then **Product > Run**.

The new version is installed over the old one, so your settings and readings are kept.

!!! warning
    Do **not** delete the app from your iPhone before you update.

If you have changed any of the code, run `git stash` before `git pull` and `git stash pop` after it. If you have not changed anything, you don't need this.

## Build problems

| Problem | What to do |
| --- | --- |
| Xcode says that there is no such module or that a package is missing | Check that you opened `xdrip.xcworkspace`. Then select **File > Packages > Resolve Package Versions**. |
| There is a signing error or no team is selected | Check that `xDripConfigOverride.xcconfig` is in the `xdripswift` folder, that the Team ID is correct and that your account is in Xcode. |
| Your iPhone is not in the list | Unlock it, select **Trust** and try another cable. |
| Xcode says that it doesn't support your version of iOS | Update Xcode. |
| The Watch app doesn't install | Open the **Watch** app on your iPhone, find xDrip4iOS and select **Install**. |
| The app stopped opening after some time | The signature has expired. Build it again. |

If you need to ask for help, copy the **first** error that Xcode shows. The others are often caused by the first one.
