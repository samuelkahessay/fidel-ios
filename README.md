# Fidel for iOS

The native Amharic course uses SwiftUI and SwiftData. Open Fidel.xcodeproj in Xcode 26, select the Fidel scheme and run on an iOS 26 simulator. The app bundles the course and pronunciation audio. Running a lesson requires no content server.

This repository starts at the [Fidel revision](https://github.com/samuelkahessay/fidel/tree/c9ad01e35307604fcd5e537329e36da60a2250d0). The original project retains the earlier history. Continue to submit language corrections to Fidel. CURRICULUM_REVISION pins the bundled curriculum tag and source commit.

Run `ci_scripts/verify_synckit_vendor.sh` to check SyncKit. Run the Fidel tests in Xcode before moving release automation. The existing Xcode Cloud workflow still targets the original repository.
