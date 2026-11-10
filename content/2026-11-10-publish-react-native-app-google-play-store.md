Title: How to Publish a React Native App on the Google Play Store: A Complete Step-by-Step Guide
Date: 2026-11-10
Category: Mobile Development
Tags: react-native, android, google-play, play-console, app-release, mobile
Summary: A step-by-step guide to publishing a React Native app on Google Play, covering developer account verification, app signing, AAB builds, store listing, policy declarations, testing tracks, production release, updates and post-launch maintenance.

Building a React Native app is only half the journey. The other half is getting it in front of users on the Google Play Store. The process has several moving parts: developer account verification, app signing, store listing, policy declarations, testing tracks and production review. This guide walks through all of them in order, so you can go from a finished app to a live listing without surprises.

## Table of Contents

1. Create your Google Play Console developer account
2. Complete the account verifications
3. Prepare your app for release
4. Generate a signed Android App Bundle (AAB)
5. Create your app in Play Console
6. Complete the app content declarations
7. Build your store listing
8. Test before you go live
9. Release to production
10. Publish updates
11. After launch: monitor and maintain
12. Common mistakes to avoid
13. Final pre-submission checklist

## 1. Create Your Google Play Console Developer Account

Start at the Google Play Console website and sign in with the Google account you want to own the developer account.

You will choose between two account types:

- **Personal account:** for individual developers.
- **Organization account:** for registered companies. This requires a D-U-N-S number and company documents.

You will also pay a one-time registration fee of 25 USD. Then fill in your developer name, contact details, address and website.

**Tip:** Enter phone numbers in full international format with no spaces, for example `+CountryCodeNumber`. Forms that show a "format" error are usually rejecting spaces or a missing "+" sign.

## 2. Complete the Account Verifications

Before you can create an app, Google requires several verifications. On the Console home page you will see a checklist. Complete it in this order, because later steps stay locked until earlier ones are approved.

### Step 1: Verify your identity

Upload a clear, unedited government-issued ID. Organization accounts also need to provide a D-U-N-S number and business documents. Never edit or alter documents, because that causes verification to fail. Review typically takes a few days, and you will get an email when it finishes.

### Step 2: Verify your website (organization accounts)

- Add your domain as a property in Google Search Console.
- Verify it with a DNS TXT record at your domain registrar.
- Make sure the website URL in Play Console matches the verified property.
- In Play Console, send the website verification request and approve it in Search Console if prompted.
- DNS changes can take anywhere from minutes to a few hours to propagate.

### Step 3: Verify your phone numbers

This unlocks only after identity and website verification are approved. You will verify both your contact phone number and your developer phone number by SMS or voice call.

If you see a generic "unexpected error" during phone verification:

- Wait a few minutes and retry, but stop for about 24 hours if it keeps failing, since too many attempts can trigger a temporary limit.
- Switch from SMS to a voice call.
- Try an incognito window with extensions and ad blockers disabled.
- Sign out of other Google accounts.
- Turn off VPNs and Do Not Disturb mode, which can block OTP messages.
- If it still fails, contact Play Console support with the error code and a screenshot.

### Step 4: Declare your trader status (EU requirement)

Under the EU Digital Services Act, you must declare whether you are a trader. Companies typically declare as traders. If you are a trader, your contact details are shown publicly to users in the EU. Skipping this can remove your app from distribution there.

## 3. Prepare Your App for Release

Before building, check these items.

- **App name:** set the final display name, ideally 30 characters or fewer.
- **Application ID:** set your final package name, for example `com.yourcompany.yourapp`. It can never be changed after publishing.
- **Icons:** provide adaptive icons for all screen densities.
- **Splash screen:** configure it so it matches your launch theme.
- **Permissions:** remove everything your app does not need. Sensitive permissions such as camera, location and storage may need justification.
- **Target SDK:** Google raises the minimum required target API level regularly, so check the latest requirement before building.
- **Privacy policy:** publish it at a public, reachable URL. It must accurately describe the data your app collects.
- **Clean up:** remove debug code, test endpoints and developer menus from the release build.

Versioning lives in `android/app/build.gradle`:

```groovy
defaultConfig {
    applicationId "com.yourcompany.yourapp"
    minSdkVersion 23
    targetSdkVersion 34
    versionCode 1
    versionName "1.0.0"
}
```

`versionCode` is an integer that must increase with every upload. `versionName` is the user-facing version.

## 4. Generate a Signed Android App Bundle (AAB)

Google Play requires the AAB format for new apps.

Create an upload keystore (do this once):

```bash
keytool -genkeypair -v -storetype PKCS12 \
  -keystore my-release-key.keystore \
  -alias my-key-alias \
  -keyalg RSA -keysize 2048 -validity 10000
```

Important rules for your keystore:

- Back it up in at least two secure places.
- Never commit it, or its passwords, to version control.
- Store credentials in `gradle.properties` outside the repo, or in CI secrets.

Add the credentials to `gradle.properties`:

```properties
MYAPP_UPLOAD_STORE_FILE=my-release-key.keystore
MYAPP_UPLOAD_KEY_ALIAS=my-key-alias
MYAPP_UPLOAD_STORE_PASSWORD=your_store_password
MYAPP_UPLOAD_KEY_PASSWORD=your_key_password
```

Then reference them in the release signing config in `android/app/build.gradle`. Enable minification and resource shrinking for release builds.

Build the bundle:

```bash
cd android
./gradlew clean
./gradlew bundleRelease
```

Your file will be at `android/app/build/outputs/bundle/release/app-release.aab`.

Always test the release build on a real device before uploading:

```bash
npx react-native run-android --variant=release
```

Release builds use R8 and Hermes, so they can behave differently from debug builds. Click through every main screen.

**A note on Play App Signing:** with Play App Signing, you sign your uploads with an upload key, and Google re-signs the app with an app signing key it stores securely. This is the default for new apps and protects you if you ever lose your upload key.

## 5. Create Your App in Play Console

Once verification is complete, the "Create app" option unlocks.

- Click **Create app**.
- Enter the app name, default language, and choose App or Game.
- Choose Free or Paid. A free app cannot be switched to paid later.
- Accept the declarations and create the app.

You will land on a dashboard with a task checklist. Work through it step by step.

## 6. Complete the App Content Declarations

Google asks you to declare how your app behaves. Answer honestly, because mismatches can lead to rejection or suspension.

- **Privacy policy:** enter the public URL.
- **App access:** if login is required, provide test credentials for reviewers.
- **Ads:** declare whether your app contains ads.
- **Content rating:** complete the IARC questionnaire accurately.
- **Target audience:** choose age groups. Targeting children triggers the Families Policy and extra requirements.
- **Data safety:** declare every type of data collected or shared, including data handled by third-party SDKs such as analytics, crash reporting and authentication.
- **Advertising ID:** declare whether your app uses it.
- **Other declarations:** government apps, financial features and health apps, if they apply.
- **AI-generated content:** if your app generates AI output, provide an in-app way for users to report offensive content.

Before filling in the Data safety form, list every SDK in your app and what each one collects. It is the most common source of review problems.

## 7. Build Your Store Listing

Your listing is your storefront. Prepare these assets in advance.

- **App name:** up to 30 characters
- **Short description:** up to 80 characters
- **Full description:** up to 4000 characters, accurate and free of keyword stuffing
- **App icon:** 512 x 512 px PNG
- **Feature graphic:** 1024 x 500 px
- **Phone screenshots:** minimum 2, ideally 4 to 8
- **Tablet screenshots:** optional but recommended if tablets are supported
- **Category and tags:** for example Education, with up to 5 tags
- **Contact email:** required and shown publicly

Make sure screenshots reflect your current UI, and keep your description honest about features.

## 8. Test Before You Go Live

Play Console offers four tracks:

- **Internal testing:** up to 100 testers, available within minutes, no review. Best for quick team QA.
- **Closed testing:** invited testers through email lists or Google Groups.
- **Open testing:** anyone can join through the Play Store.
- **Production:** the public release.

Recommended flow:

1. Upload your AAB to Internal testing.
2. Add testers by email and share the opt-in link.
3. Install from the Play Store, not by sideloading, and test the real install experience.
4. Fix issues, then promote the build.

**Closed testing requirement:** personal developer accounts created after November 2023 must usually run a closed test with at least 12 testers for 14 continuous days before applying for production access. Organization accounts are generally exempt, but your Dashboard shows the exact requirements for your account, so check it before planning your launch date.

## 9. Release to Production

- Go to **Test and release**, then **Production**, then **Create new release**.
- Upload your AAB, or promote one from a testing track.
- Add release notes.
- Review all warnings and fix any errors.
- Select the countries and regions where the app will be available.
- Optionally use a staged rollout, for example 20 percent of users first.
- Open **Publishing overview** and click **Send changes for review**.

Review times vary. New accounts can wait up to about a week, while later updates are often approved within hours to a few days. Once approved, the status shows as Published and your app appears on Google Play.

## 10. Publish Updates

Updating your app follows the same process with a higher version number.

1. Increase `versionCode` (required) and `versionName`.
2. Build with the same upload keystore. A different key is rejected.
3. Run a clean release build and test it on a real device.
4. Check whether your changes affect policy forms:
    - New permissions: update the manifest and justify sensitive ones.
    - New SDKs or data collection: update the Data safety form.
    - Changes to data handling: update your privacy policy.
    - New AI features: check the AI-generated content policy.
5. Upload the new AAB, add release notes and use a staged rollout.
6. Refresh screenshots and descriptions if the UI or features changed.

## 11. After Launch: Monitor and Maintain

Publishing is the beginning, not the end.

- **Android vitals:** watch crash and ANR rates weekly.
- **Crash reporting:** integrate a tool such as Firebase Crashlytics or Sentry.
- **Analytics:** add tracking if you need it, and reflect it in your Data safety form.
- **Reviews:** respond to user feedback, since it affects ratings and ranking.
- **Policy status:** check regularly for warnings.
- **Target API level:** Google raises the minimum roughly every year, so plan updates ahead of the deadline.
- **Halt a bad rollout:** if crashes spike, pause the rollout from the release page.

## 12. Common Mistakes to Avoid

- Accidentally signing the release build with the debug key.
- Losing the upload keystore with no backup.
- Forgetting to increase `versionCode` on updates.
- Testing only the debug build and skipping the release build.
- Data safety answers that do not match real SDK behavior.
- A privacy policy link that is broken or does not match the app.
- Targeting an outdated API level.
- Leaving the trader status undeclared for EU distribution.
- Screenshots that show an old version of the app.
- Ignoring Families Policy requirements for apps aimed at children.

## 13. Final Pre-Submission Checklist

**Account**

- [ ] Identity verified
- [ ] Website verified
- [ ] Phone numbers verified
- [ ] Trader status declared

**Build**

- [ ] Final application ID set
- [ ] `versionCode` and `versionName` updated
- [ ] Target SDK meets the current requirement
- [ ] Signed with the correct upload keystore
- [ ] Keystore backed up in two places
- [ ] Release build tested on a real device

**Console content**

- [ ] Privacy policy live and accurate
- [ ] App access details provided
- [ ] Ads, content rating and target audience completed
- [ ] Data safety form matches actual SDK behavior

**Store listing**

- [ ] Descriptions written
- [ ] Icon, feature graphic and screenshots uploaded
- [ ] Category and contact email set

**Release**

- [ ] AAB uploaded with release notes
- [ ] Tested through internal or closed testing
- [ ] Countries selected and rollout configured
- [ ] Changes sent for review

## Conclusion

Publishing on Google Play looks long at first, but most of the effort is front-loaded: verification, signing and policy declarations. Once those are in place, every future release is just a version bump, a build and a review. Prepare your assets early, keep your declarations honest, test the real release build, and use staged rollouts for safety. Follow the steps above and you will go from finished code to a live listing with far fewer surprises.

Policies and Play Console screens change often, so confirm current requirements, especially target API levels and testing rules, in the official Play Console Help Center before each release.
