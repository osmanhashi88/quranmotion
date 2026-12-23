# QuranMotion: getting it on Google Play (and later the App Store)

## What is ready
- **The Android app** is built automatically on GitHub every time the website changes.
  Download it: github.com/osmanhashi88/quranmotion → Actions → "Android app" → latest run → **QuranMotion-Android** (bottom of the page).
  Inside: **QuranMotion-test.apk** (install on your phone to try it).
- **The iPhone app project** is in the `app/ios` folder (for later, needs an Apple Developer account).
- **Store text, graphics and answers** are below and in this pack.

## Step 1 (you): Google Play account
1. QuranMotion Gmail account: **myquranmotion@gmail.com** (done).
2. Go to play.google.com/console, sign in with it, pay the one-time $25.
3. Choose **Personal** (quick) or **Organisation** (needs a D-U-N-S number).
   A personal account must run a closed test with **12 testers for 14 days** before going public.

## Step 2 (together): the upload key
Google Play needs the app signed with an upload key that only you keep.
We make it together, add it to GitHub as two private secrets (ANDROID_KEYSTORE_B64 and ANDROID_KEYSTORE_PASSWORD),
and the build then also makes **QuranMotion-release.aab**, the file you upload to Play.
Keep the key file and password safe forever (Google Drive + USB stick).

## Step 3 (together): create the app in Play Console
- App name: **QuranMotion** · Default language: English (UK) · App · Free
- Store listing: paste the text below, upload the icon, banner and screenshots from this pack.
- Upload QuranMotion-release.aab to **Testing → Closed testing**, add your 12 testers' Gmail addresses.
- After 14 days of testing: **Production → Create release**.

## Store listing text
**Short description (80 max)**
Turn Quran pages hands free: wave your hand, say next, or recite and it follows

**Full description**
QuranMotion is a full Madinah mushaf you can read without touching the screen.

Read the Quran in the bold King Fahd Madinah script, fitted to your screen, with paper and night themes.

Hands free, three ways:
• Hand wave: wave your hand in front of the camera to change the page.
• Voice: change the page with your voice. Say "next", "back", "surah 36", "page 50" or "juz 30".
• Recite: read aloud and the ayah you are reading lights up in blue. It follows you, turns the page at the end, and finds any ayah you jump to.

Also:
• Translations in many languages
• Bookmarks, continue reading and recent pages
• Jump to any surah, juz or page
• Works offline once opened

The camera and microphone are only used on your phone while you use those features. Nothing is recorded, stored or sent anywhere.

**Category:** Books & Reference · **Tags:** Quran, Islam, Mushaf, Reading
**Website:** https://quranmotion.com · **Privacy policy:** https://quranmotion.com/privacy.html
**Contact email:** myquranmotion@gmail.com

## Play Console questions (answers)
- **Ads:** No ads.
- **App access:** All features available without login.
- **Content rating questionnaire:** Category "Reference, News, or Educational". Answer **No** to violence, sexual content, language, controlled substances, gambling, user interaction/sharing, location sharing, purchases. Result: Everyone / PEGI 3.
- **Target audience:** 13 and over (choosing under 13 brings extra Families rules).
- **News app:** No.
- **Data safety:**
  - Does the app collect or share user data? **No.**
  - Camera and microphone are used on the device only and nothing is sent, so they are not "collected".
  - (Visit counting on the website uses GoatCounter with no cookies and no personal data.)
- **Government app / financial / health:** No.
- **Permissions declared:** Camera (hand gestures), Microphone (voice and recitation).

## Graphics in this pack
- `app-icon-512.png` store icon (512 x 512)
- `feature-graphic-1024x500.png` store banner
- `screenshots/phone-*.png` phone screenshots (1080 x 1920)
- `screenshots/wide-1-tablet.png` tablet screenshot

## Later: Apple App Store
- Apple Developer account, $99 a year (developer.apple.com).
- Build in the cloud (Codemagic or GitHub's Mac machines), no Mac needed.
- Voice and Recite use Apple's own speech recognition in the app (already wired in).
