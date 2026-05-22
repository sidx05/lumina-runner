Play Console Service Account & CI Secrets Guide
=============================================

This guide explains how to create a Google Play service account, produce the JSON key, and add it to GitHub Actions as the `GOOGLE_PLAY_SERVICE_ACCOUNT_JSON` secret so the CI can upload the AAB to the Play Console.

1) Create a Google Cloud project (if you don't have one)
- Go to https://console.cloud.google.com/ and create or select a project.

2) Link the project in Play Console
- Open Play Console: https://play.google.com/console
- Settings (⚙️) → Developer account → API access
- Click "Link project" and choose the Google Cloud project you created.

3) Create a service account in Google Cloud
- Open the Google Cloud Console: https://console.cloud.google.com/iam-admin/serviceaccounts
- Select the linked project and click "Create Service Account".
- Give it a name like `lumina-play-uploader`.

4) Grant roles to the service account
- In Play Console > API access, find the newly created service account and grant it rights to manage releases:
  - Under "Grant access", choose the account and give it the "Release manager" or similar role for managing app releases.

5) Create and download a JSON key
- In Google Cloud Console, open the service account and create a new key (JSON). Download the JSON file — keep it secure.

6) Add the JSON to GitHub Secrets
- Recommended: store the *entire JSON content* as the `GOOGLE_PLAY_SERVICE_ACCOUNT_JSON` Actions secret.

Manual (GitHub UI) instructions:
  - Open your repository on GitHub → Settings → Secrets and variables → Actions → New repository secret
  - Name: `GOOGLE_PLAY_SERVICE_ACCOUNT_JSON`
  - Paste the entire JSON file contents into the Value field and save.

CLI (GitHub CLI) instructions:
  - If you have the file locally and `gh` installed and authenticated, run:

```
gh secret set GOOGLE_PLAY_SERVICE_ACCOUNT_JSON --body-file=./path/to/service-account.json
```

7) Verify CI picks up the secret
- Our workflow (`.github/workflows/android-ci.yml`) uploads the AAB to the internal track only on pushes to the `release` branch and when this secret exists.
- To test locally before pushing secrets, you can run the build commands and examine `app/build/outputs/bundle/release/app-release.aab`.

8) Troubleshooting
- Permission errors: Ensure in Play Console you granted the service account the needed release permissions.
- CI errors: Check the workflow logs for upload step; the action `r0adkll/upload-google-play` will print helpful errors.

Security notes
- Do NOT commit the JSON key into version control.
- Use GitHub repository secrets or an organization secret with appropriate access controls.
