import 'package:firebase_app_check/firebase_app_check.dart';
import 'package:firebase_core/firebase_core.dart';
import 'package:flutter/foundation.dart' show kIsWeb;
import '../firebase_options.dart';
import 'app_check_config.dart';
import 'cloud.dart';
import 'firebase_cloud.dart';

/// Uses Firebase when firebase_options.dart is filled in, otherwise local demo mode.
Future<Cloud> createCloud() async {
  if (!DefaultFirebaseOptions.isConfigured) return LocalCloud();
  try {
    await Firebase.initializeApp(options: DefaultFirebaseOptions.currentPlatform);
    await _activateAppCheck();
    return FirebaseCloud();
  } catch (_) {
    return LocalCloud();
  }
}

/// Lets Firebase check that requests come from this app. Needed by the AI assistant.
Future<void> _activateAppCheck() async {
  try {
    // On the web, App Check needs a reCAPTCHA key. Until one is pasted in, skip it.
    if (kIsWeb && kRecaptchaSiteKey.startsWith('PASTE')) return;
    await FirebaseAppCheck.instance.activate(
      providerWeb: kRecaptchaEnterprise
          ? ReCaptchaEnterpriseProvider(kRecaptchaSiteKey)
          : ReCaptchaV3Provider(kRecaptchaSiteKey),
      providerAndroid: kAndroidAppCheck == 'playIntegrity'
          ? const AndroidPlayIntegrityProvider()
          : const AndroidDebugProvider(),
    );
  } catch (_) {
    // The app keeps working without App Check. Only the assistant is affected.
  }
}
