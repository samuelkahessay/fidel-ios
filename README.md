# Fidel for iOS

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset=".github/readme/seven-forms-still.jpg">
  <img src=".github/readme/seven-forms.svg" width="100%" alt="The Amharic letter ለ written in its seven vowel forms, lä, lu, li, la, le, l and lo, one stroke at a time.">
</picture>

The native version of [Fidel](https://github.com/samuelkahessay/fidel), a free Amharic course for English speakers. It is written in SwiftUI and SwiftData and carries the whole course and its pronunciation audio inside the app, so lessons need no content server. The strokes above come from the app's own tracing data.

[Use Fidel in your browser](https://samuelkahessay.github.io/fidel/) · [Curriculum and web source](https://github.com/samuelkahessay/fidel) · [Suggest a correction](https://github.com/samuelkahessay/fidel/issues/new?template=content-correction.yml)

## What's in the app

- **Lessons** on an open path, with the script taught inside the lessons that use it.
- **Practice**: flashcards, quizzes, sentence building, cloze, reading, match pairs, pronunciation and character tracing.
- **Selam**, a conversational tutor that runs on Apple's on-device model. It appears only on devices with Apple Intelligence turned on.
- **Progress** with iCloud sync, and JSON backups that are compatible with the web app.

## Build and run

You need Xcode 26 and an iOS 26 simulator.

1. Open `Fidel.xcodeproj`.
2. Select the Fidel scheme.
3. Run on an iOS 26 simulator.

Run the tests in Xcode, and check the vendored SyncKit package with:

```sh
ci_scripts/verify_synckit_vendor.sh
```

## Curriculum

Lessons, vocabulary and audio are maintained in the [Fidel repository](https://github.com/samuelkahessay/fidel), so please send language corrections there. `CURRICULUM_REVISION` pins the tag and source commit bundled in this app.

## History

This repository starts at the [Fidel revision](https://github.com/samuelkahessay/fidel/tree/c9ad01e35307604fcd5e537329e36da60a2250d0) it was split from. The original project keeps the earlier history. The existing Xcode Cloud workflow still targets the original repository, so run the Fidel tests in Xcode before moving release automation.

## License

[MIT](LICENSE)
