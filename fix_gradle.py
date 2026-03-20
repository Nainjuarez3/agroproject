import re

with open('android-sdk-v5-uxsdk/build.gradle', 'r') as f:
    text = f.read()

replacements = {
    'Integer.parseInt(project.ANDROID_COMPILE_SDK_VERSION)': '34',
    'Integer.parseInt(project.ANDROID_MIN_SDK_VERSION)': '24',
    'Integer.parseInt(project.ANDROID_TARGET_SDK_VERSION)': '34',
    "apply plugin: 'kotlin-android'": "//apply plugin: 'kotlin-android'",
    'deps.annotation': "'androidx.annotation:annotation:1.5.0'",
    'deps.appcompat': "'androidx.appcompat:appcompat:1.6.1'",
    'deps.multidex': "'androidx.multidex:multidex:2.0.1'",
    'deps.legacySupport': "'androidx.legacy:legacy-support-v4:1.0.0'",
    'deps.recyclerview': "'androidx.recyclerview:recyclerview:1.3.0'",
    'deps.okio': "'com.squareup.okio:okio:3.2.0'",
    'deps.wire': "'com.squareup.wire:wire-runtime:4.5.2'",
    'deps.constraintLayout': "'androidx.constraintlayout:constraintlayout:2.1.4'",
    'deps.lifecycleJava8': "'androidx.lifecycle:lifecycle-common-java8:2.6.1'",
    'deps.lifecycleRuntime': "'androidx.lifecycle:lifecycle-runtime-ktx:2.6.1'",
    'deps.lifecycleProcess': "'androidx.lifecycle:lifecycle-process:2.6.1'",
    'deps.media': "'androidx.media:media:1.6.0'",
    'deps.kotlinLib': "'org.jetbrains.kotlin:kotlin-stdlib:1.9.0'",
    'deps.ktxCore': "'androidx.core:core-ktx:1.10.1'",
    'deps.rx3Android': "'io.reactivex.rxjava3:rxandroid:3.0.2'",
    'deps.wpmzSdk': "'com.dji:wpmz:1.0.4'",
    'deps.rx3Kt': "'io.reactivex.rxjava3:rxkotlin:3.0.1'",
    'deps.lottie': "'com.airbnb.android:lottie:6.0.0'",
    'deps.cardview': "'androidx.cardview:cardview:1.0.0'",
    'deps.mikepenzCommunityMaterial': "'com.mikepenz:community-material-typeface:2.0.46.1@aar'",
    'deps.mikepenzGoogleMaterial': "'com.mikepenz:google-material-typeface:3.0.1.4.original@aar'",
    'deps.mikepenzIconicsViews': "'com.mikepenz:iconics-views:5.2.8@aar'",
    'deps.mikepenzIconicsCore': "'com.mikepenz:iconics-core:5.2.8@aar'",
    'deps.mikepenzIonicons': "'com.mikepenz:ionicons-typeface:2.0.1.5@aar'",
    'deps.material': "'com.google.android.material:material:1.9.0'",
    'deps.maplibreTurf': "'org.maplibre.gl:android-plugin-turf:5.9.0'",
    'deps.maplibreSdk': "'org.maplibre.gl:android-sdk:10.0.2'",
    'deps.playservicesplaces': "'com.google.android.gms:play-services-places:17.0.0'",
    'deps.playservicesmaps': "'com.google.android.gms:play-services-maps:18.1.0'",
    'deps.playserviceslocation': "'com.google.android.gms:play-services-location:21.0.1'",
    'deps.playservicesbase': "'com.google.android.gms:play-services-base:18.2.0'",
    'deps.aircraftProvided': "'com.dji:dji-sdk-v5-aircraft-provided:5.10.0'",
    'deps.aircraft': "'com.dji:dji-sdk-v5-aircraft:5.10.0'"
}

for k, v in replacements.items():
    text = text.replace(k, v)

with open('android-sdk-v5-uxsdk/build.gradle', 'w') as f:
    f.write(text)
print('Done!')
