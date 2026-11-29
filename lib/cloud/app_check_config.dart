/// App Check settings. See APPCHECK_SETUP.md.
///
/// Web: create a score-based key in Google Cloud, Fraud Defense (formerly reCAPTCHA Enterprise),
/// for the domain nithyav7.github.io, and paste its key here.
const kRecaptchaSiteKey = '6LcFjDcuAAAAAKT-arF0PSIHZtUaaWhRyY1UUDM0';

/// true for Fraud Defense (reCAPTCHA Enterprise). Google has deprecated the older
/// reCAPTCHA Classic, so leave this true unless the Firebase console offers only v3.
const kRecaptchaEnterprise = true;

/// Android: 'debug' works on phones whose debug token you register in the Firebase console.
/// 'playIntegrity' is for apps installed from Google Play.
const kAndroidAppCheck = 'debug';
