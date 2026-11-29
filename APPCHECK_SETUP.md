# App Check: keep the AI assistant working after 21 January 2027

Firebase requires App Check for the assistant. Until now you have had it switched to "Unenforced", which only works until 21 January 2027. After that date, Firebase turns it back on and the assistant only works if the app sends a valid App Check token. This guide makes the app send one.

The rest of the app does not depend on this. Only the assistant does.

## Part A: the web version (about 15 minutes)

Google has deprecated the older "reCAPTCHA Classic" and now points to **Fraud Defense** (the new name for reCAPTCHA Enterprise). The Firebase console shows the same warning. Use Fraud Defense. Firebase's guide says it works on the free Spark plan, with fewer choices for the risk threshold.

1. Open https://console.cloud.google.com/security/recaptcha and sign in with the same Google account.
2. Check the project name at the top. It must be your Firebase project, `equipshare-b8836`. Switch with the project picker if not.
3. If it asks you to enable the **reCAPTCHA Enterprise API**, click **Enable**.
4. Click **Create key** and fill it in:
   - **Display name:** equishare web
   - **Platform type:** Web
   - **Domains:** `nithyav7.github.io`. Do not add `localhost`.
   - Leave **Use checkbox challenge** unselected, so the key is score-based and invisible.
   - Click **Create key**.
5. Copy the **key ID**. It is a long code, and it is not secret.
6. In the Firebase console, open **Security**, then **App Check**, then the **Apps** tab.
7. Find `equishare-web`, click the **+** next to **Fraud Defense (formerly known as reCAPTCHA Enterprise)**, paste the key ID, leave the other settings as they are, and click **Save**.
8. On GitHub, open `lib/cloud/app_check_config.dart`, click the pencil icon, replace `PASTE_RECAPTCHA_SITE_KEY` with the key ID, and click **Commit changes**. Leave `kRecaptchaEnterprise` set to `true`.
9. Wait for the build to turn green, open the web link, press Cmd + Shift + R, sign in, and ask the assistant a question.
10. In Firebase, open **App Check**, then the **APIs** tab, then **Firebase AI Logic**. After a few questions, **Verified requests** should go above zero.
11. When it does, turn enforcement back on: click **Set up**, choose **Enforced** for baseline protection, choose **Disabled** for replay protection, and continue.

If you already created a key at the older reCAPTCHA admin page, you can ignore or delete it. The app does not use it.

## Part B: the Android app

Google Play Integrity usually passes only for apps installed from Google Play, so a sideloaded APK needs a different route. Choose one.

**Option 1: debug token for your own test phones (needs a cable and a Mac)**
1. On the phone, open **Settings, About phone**, tap **Build number** seven times, then turn on **USB debugging** in **Developer options**.
2. On the Mac, install the tools: `brew install android-platform-tools`.
3. Plug in the phone and run `adb logcat | grep -i DebugAppCheckProvider`.
4. Open the app on the phone and ask the assistant a question. A line appears that contains a long code. That code is the debug token.
5. In Firebase, open **App Check**, then **Apps**, find your Android app, open its menu, choose **Manage debug tokens**, and add the code.
6. Ask the assistant again. It should answer. Each phone has its own token, so repeat for each test phone.

The setting `kAndroidAppCheck = 'debug'` in `app_check_config.dart` is already the default.

**Option 2: use Google Play (for real users)**
Publish through Google Play (an internal test track is enough), register the app's SHA-256 fingerprint in Firebase, enable the Play Integrity API, and change `kAndroidAppCheck` to `'playIntegrity'`.

**Option 3: use the web version on phones**
The web link works on any phone once Part A is done.

## Keep your debug tokens private
A debug token lets a device skip the checks. Never paste one into a file in GitHub.

## Model names without a new release
The assistant reads its list of Gemini model names from Firebase Remote Config. If Google retires a model, change the list instead of the code:
1. In Firebase, open **Run**, then **Remote Config** (or search for it).
2. Click **Create configuration** and add a parameter named `ai_models`.
3. Set its value to model names separated by commas, in the order to try them, for example `gemini-3.8-flash,gemini-3.5-flash-lite`.
4. Click **Publish changes**. Phones pick it up within about an hour.
