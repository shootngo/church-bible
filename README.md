# My church Bible

Frank's own Bible for church: World English Bible and King James, verse notes (Bible study and sermon), highlights, bookmarks, read-aloud with separate voices, and Broadway Baptist's Sunday sermon notes.

## What's in here

- `index.html`: the whole app
- `web.json`, `kjv.json`: the Bible text (both public domain)
- `sermons/index.json`: Sunday sermon notes from Broadway Baptist Church's weekly worship guide
- `tools/fetch_sermon.py` and `.github/workflows/sermons.yml`: fetch the new sermon notes every Sunday morning
- `sw.js`, `manifest.webmanifest`, icons: let the app work offline and install on a phone or Surface
- `firebase-config.js`, `firestore.rules`: syncing notes between devices (off until filled in)

## Setup steps (one time)

### 1. Put the app online with GitHub Pages
1. Create a repository named `church-bible` under the `shootngo` account and upload these files.
2. The repository has to be public for free GitHub Pages. Only the app and Bible text are in it; your notes are never stored here.
3. In the repository, open Settings, then Pages. Under "Build and deployment", choose "Deploy from a branch", branch `main`, folder `/ (root)`, and save.
4. After a minute the app is at https://shootngo.github.io/church-bible/
5. Open Settings, then Actions, then General, and make sure "Read and write permissions" is chosen under Workflow permissions, so the Sunday job can save the sermon notes.

### 2. Turn on syncing between your phone and Surface (Firebase)
1. Go to console.firebase.google.com, signed in with your Google account, and add a project (Google Analytics can be off).
2. In the project, choose Build, then Authentication, then Get started, and turn on Google as a sign-in method.
3. In Authentication, open Settings, then Authorized domains, and add `shootngo.github.io`.
4. Choose Build, then Firestore Database, then Create database (production mode, a US location).
5. In Firestore, open Rules, paste in everything from `firestore.rules`, and publish.
6. Open Project settings (the gear), add a Web app, and copy the four values `apiKey`, `authDomain`, `projectId` and `appId` into `firebase-config.js`.
7. Open the app on each device, go to Settings, then "Sync between your devices", and tap "Sign in with Google".

The free Firebase plan is plenty for one person's notes.

## How syncing works
Each device keeps all your notes on the device, so the app works with no signal. When you're signed in, changes go up to your private Firebase space and come down to your other device within a few seconds. If you change the same note on two devices, the newer change wins. Deleted notes and highlights stay deleted on both.

## Sunday sermon notes
Every Sunday morning, a job on GitHub reads Broadway's weekly worship guide, finds the Sermon Notes PDF, and saves the title, preacher, passage, series and outline in `sermons/index.json`. The app shows the latest one at the top of Notes, with "Start sermon notes" to begin a note with the header and outline already filled in. You can also run the job by hand: Actions, then "Sunday sermon notes", then "Run workflow".
