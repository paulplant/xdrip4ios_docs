# Browser build with Fastlane

In this page, we will go through how to build xDrip4iOS from your web browser. You **don't need a Mac**. GitHub builds the app for you and sends it to your own TestFlight, so that you can install it on your iPhone.

There are quite a lot of steps, but don't be put off by that. You only have to do most of them once. After that, a new version is built for you automatically every month.

## How does it work?

You will use three things and it helps to know what they do:

- **GitHub** is the website where the xDrip4iOS code is stored. You will make your own copy of it, which is called a *fork*.
- **GitHub Actions** are the buttons that you will press to do each step. GitHub calls each one a *workflow*.
- **App Store Connect** is the Apple website that gives the app to TestFlight.

GitHub needs permission to talk to Apple in your name. To do this, you will create six codes, which are called *secrets*, and save them in GitHub.

## What you need

- a [GitHub account](https://github.com/signup), which is free
- a paid [Apple Developer](https://developer.apple.com/programs/) account, which costs about 100 EUR or USD per year
- a computer with a web browser. Any type is fine, but a phone is too small for this.
- about two hours for the first time.

If you have only just paid for your Apple Developer account, you might have to wait a day or two until Apple activates it.

If you already build Loop, Loop Follow, Trio or iAPS in this way, you can use the same secrets. You will be able to skip a lot of the steps.

!!! info
    Apple stops every TestFlight build after **90 days**. This is why a new one is built every month, even if nothing has changed.

## Automatic builds

When everything is set up, GitHub will do this for you:

- **Every Wednesday** it checks if there is a new version of xDrip4iOS. If there is, it builds it.
- **On the first day of every month** it builds the app again, even if there is no new version.

You will see a green check mark each time, but this doesn't always mean that there is a new app. If it finished in a couple of minutes, it only checked and there was nothing new. A real build takes more than 20 minutes.

## Save the six secrets

You will need the six secrets below. Four come from Apple, one comes from GitHub and you invent the last one yourself. You must write the names exactly as they are shown, in capital letters.

| Secret | Source |
| --- | --- |
| `TEAMID` | Apple Developer account |
| `FASTLANE_ISSUER_ID` | App Store Connect API key |
| `FASTLANE_KEY_ID` | App Store Connect API key |
| `FASTLANE_KEY` | Downloaded App Store Connect API private key |
| `GH_PAT` | GitHub personal access token |
| `MATCH_PASSWORD` | A password that you create |

Save each value in a plain text file whilst you do the setup. Don't use Word or Pages, because they can change some of the characters without telling you.

!!! warning
    These secrets give access to your Apple and GitHub accounts. **Never** share them with anybody and check that they are not visible in any screenshot. Nobody who helps you will ever need to see them.

## Create an App Store Connect API key

This will give you the four Apple secrets. If you already have them from another app, use the same ones and go to the next section.

1. Open [Certificates, Identifiers & Profiles](https://developer.apple.com/account/resources/certificates/list).
2. Copy the **Team ID** shown for your developer account and save it as `TEAMID`.
3. Open [App Store Connect API keys](https://appstoreconnect.apple.com/access/api).
4. Create a key with **Admin** access and name it `FastLane API Key`.
5. Save the Issuer ID as `FASTLANE_ISSUER_ID`.
6. Save the Key ID as `FASTLANE_KEY_ID`.
7. Download the private key file. Keep it safe, because Apple only lets you download it **once**.
8. Open the file in a plain-text editor and copy all of its contents, including the `-----BEGIN PRIVATE KEY-----` and `-----END PRIVATE KEY-----` lines. Save this as `FASTLANE_KEY`.

## Create a GitHub personal access token

If you already use browser builds for another app, you can reuse the same `GH_PAT`.

1. Create a [classic personal access token](https://github.com/settings/tokens/new).
2. Enter `FastLane Access Token` as its name.
3. Select **No expiration**.
4. Select the `workflow` scope. GitHub will also select the required `repo` permissions.
5. Select **Generate token**.
6. Copy the token immediately and save it as `GH_PAT`.

Check that `workflow` is selected. Without it, the automatic builds will not work.

## Create the Match password

Invent a strong password and save it as `MATCH_PASSWORD`. It protects the Apple certificates that will be stored in a private area of your GitHub account called *Match-Secrets*.

Keep this password. If you lose it, you will have to delete Match-Secrets and create the certificates again.

## Fork the xdripswift repository

1. Open the official [xdripswift repository](https://github.com/JohanDegraeve/xdripswift).
2. Select **Fork**.
3. Create the fork in your GitHub account or in a GitHub organisation that you control.

If you build several apps, you can use a GitHub organisation. Then you only have to save the secrets once and all of your apps can use them.

## Add the secrets to GitHub

If the fork belongs to your personal account:

1. Open the fork.
2. Select **Settings > Secrets and variables > Actions**.
3. Open the **Secrets** tab.
4. Add each of the following as a repository secret:
   - `TEAMID`
   - `FASTLANE_ISSUER_ID`
   - `FASTLANE_KEY_ID`
   - `FASTLANE_KEY`
   - `GH_PAT`
   - `MATCH_PASSWORD`.

If the fork belongs to an organisation, add the same Actions secrets in the organisation settings and allow the xdripswift repository to use them.

Do not create `ENABLE_NUKE_CERTS` for xDrip4iOS. Certificate renewal is explained later on this page.

## Validate the secrets

1. Open the **Actions** tab of your xdripswift fork.
2. Enable GitHub Actions if prompted.
3. Select **1. Validate Secrets**.
4. Select **Run workflow**, then select the green **Run workflow** button.
5. Wait for the workflow to finish with a green check mark.

If you see a red cross, open it and read the error. It is nearly always a secret that was copied incorrectly. If nothing seems to happen, refresh the page.

## Add the Apple identifiers

1. Open the **Actions** tab of the fork.
2. Select **2. Add Identifiers**.
3. Select **Run workflow**, then select the green **Run workflow** button.
4. Wait for the workflow to finish with a green check mark.

This tells Apple the names of the app, the Watch app and the widgets.

## Create the App Groups

An App Group lets different apps share information on the same iPhone. xDrip4iOS uses one to send your glucose to its own widgets, and to Loop, iAPS or Trio if you use them. You need to create both, even if you don't use those apps.

### Loop App Group

Skip this section if you previously built xDrip4iOS or Loop with the same Apple Developer account.

1. Open [Register an App Group](https://developer.apple.com/account/resources/identifiers/applicationGroup/add/).
2. Enter `Loop App Group` as the description.
3. Enter `group.com.TEAMID.loopkit.LoopGroup` as the identifier, replacing `TEAMID` with your Apple Team ID.
4. Select **Continue**, then **Register**.

### Trio App Group

Skip this section if you previously built xDrip4iOS or Trio with the same Apple Developer account.

1. Open [Register an App Group](https://developer.apple.com/account/resources/identifiers/applicationGroup/add/).
2. Enter `Trio App Group` as the description.
3. Enter `group.org.nightscout.TEAMID.trio.trio-app-group` as the identifier, replacing `TEAMID` with your Apple Team ID.
4. Select **Continue**, then **Register**.

## Add the App Groups to the identifiers

Open [Certificates, Identifiers & Profiles](https://developer.apple.com/account/resources/identifiers/list). Configure each identifier created by the workflow.

| Name | Identifier |
| --- | --- |
| xdrip | `com.TEAMID.xdripswift` |
| xDrip Notification Context Extension | `com.TEAMID.xDripNotificationContextExtension` |
| xDrip Watch App | `com.TEAMID.xdripswift.watchkitapp` |
| xDrip Watch Complication Extension | `com.TEAMID.xdripswift.watchkitapp.xDripWatchComplication` |
| xDrip Widget Extension | `com.TEAMID.xdripswift.xDripWidget` |

For each identifier:

1. Select the identifier.
2. Find **App Groups** and select **Configure**.
3. Select **Loop App Group**.
4. For the main `xdrip` identifier, also select **Trio App Group**.
5. Select **Continue**, **Save**, then **Confirm**.

The displayed names can differ if the identifiers were created by an earlier Xcode build. Match them using the identifier values.

## Create the App Store Connect app

Skip this section if this Apple Developer account already has an App Store Connect app using `com.TEAMID.xdripswift`.

1. Open [Apps](https://appstoreconnect.apple.com/apps) in App Store Connect.
2. Select the blue add button and choose **New App**.
3. Select **iOS**.
4. Enter a unique App Store Connect name. This does not change the `xDrip4iOS` name shown on the phone.
5. Select the primary language.
6. Select the bundle ID matching `com.TEAMID.xdripswift`.
7. Enter an SKU, such as `123`.
8. Select **Full Access**, then select **Create**.

You will see many other empty fields, such as screenshots and descriptions. You don't need them, because the app will not be in the App Store.

## Create the signing certificates

1. Return to the **Actions** tab of the xdripswift fork.
2. Select **3. Create Certificates**.
3. Select **Run workflow**, then select the green **Run workflow** button.
4. Wait for the workflow to finish with a green check mark.

You will now have a new private repository called Match-Secrets. Do **not** edit it, rename it or make it public.

## Build xDrip4iOS

1. Open the **Actions** tab of the fork.
2. Select **4. Build xDrip4iOS**.
3. Select **Run workflow**, then select the green **Run workflow** button.
4. Wait for the workflow to build and upload the app.
5. Open [Apps](https://appstoreconnect.apple.com/apps) in App Store Connect and wait for Apple to process the build.

The first build will take some time, so go and do something else. Before it builds the app, GitHub also runs all of our automatic tests. If one of them fails, the build stops.

## Add TestFlight users

You need to do this for yourself first. You can then invite up to 100 people in total. For each person:

1. Add the person in [Users and Access](https://appstoreconnect.apple.com/access/users) in App Store Connect.
2. Open the xDrip4iOS app in App Store Connect.
3. Open **TestFlight** and create or select an internal testing group.
4. Add the processed build to that group.
5. Add the App Store Connect user to the group.

The invited person can then install or update xDrip4iOS using Apple's TestFlight app. See [Install with TestFlight](testflight.md) for the installation steps.

In the United States, the Apple Account holder must be at least 13 years old to install with TestFlight. For a younger user, an adult must sign in to **Media & Purchases** on the child's phone. See [TestFlight for a child](https://loopkit.github.io/loopdocs/browser/phone-install/#testflight-for-a-child) for more information.

For more details, see [TestFlight overview](https://loopkit.github.io/loopdocs/browser/tf-users/) and [Install on phone](https://loopkit.github.io/loopdocs/browser/phone-install/) in LoopDocs.

## The alive branch

You will see a branch called `alive` in your fork. It is used to check for new versions. Do **not** delete it or change it.

GitHub can switch off the automatic builds if nothing changes in your fork for 60 days. If this happens, open the **Actions** tab and enable them again. This is why you should look at TestFlight from time to time and check that you have a recent build.

## Annual certificate renewal

Apple Distribution certificates expire. Apple normally sends an email before the current certificate expires.

If you also build Loop, Trio, or another app that automatically renews the shared certificate, build that app first after the old certificate has been removed. Then run **3. Create Certificates** for xDrip4iOS.

If xDrip4iOS is the only app you build this way, wait until the old certificate has expired and Apple has removed it. Delete the private Match-Secrets repository, then run **3. Create Certificates** again. See [Delete Match Secrets](https://loopkit.github.io/loopdocs/browser/bb-errors/#delete-match-secrets) for more information.

## Change the automatic build behaviour

We would recommend that you don't change this. If you need to, you can add these variables in GitHub.

| `SCHEDULED_SYNC` | `SCHEDULED_BUILD` | Automatic behaviour |
| --- | --- | --- |
| `true` or not set | `true` or not set | Check weekly, build when updates are found, and build monthly |
| `true` or not set | `false` | Check weekly and build when updates are found |
| `false` | `true` or not set | Build monthly without syncing |
| `false` | `false` | Build manually |

To add a variable:

1. Open the xdripswift fork.
2. Select **Settings > Secrets and variables > Actions**.
3. Open the **Variables** tab.
4. Select **New repository variable**.
5. Enter `SCHEDULED_BUILD` or `SCHEDULED_SYNC` as the name.
6. Enter `false` as the value.
7. Select **Add variable**.

!!! warning
    If you disable the monthly build, you must run **4. Build xDrip4iOS** yourself before the 90 days have passed. If you forget, the app will stop opening.

## If a build fails

Don't worry, this happens to most people at least once.

- Open the Action that failed and look for the first error.
- Run **1. Validate Secrets** again after changing a secret.
- Confirm that `GH_PAT` includes both the `repo` and `workflow` scopes.
- Confirm that all five identifiers have the required App Groups.
- Confirm that the App Store Connect app uses the correct main bundle ID.
- Do not delete the Match-Secrets repository unless certificate renewal or signing recovery requires it.

See [Browser build errors](https://loopkit.github.io/loopdocs/browser/bb-errors/) in LoopDocs for additional GitHub Actions, Fastlane, certificate, and TestFlight troubleshooting.
