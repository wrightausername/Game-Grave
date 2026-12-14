# Signing Game Grave builds (removes "Windows protected your PC")

The Windows build signs the app, the Updater and the installer with Microsoft Artifact Signing (formerly Trusted
Signing) as soon as the six repository secrets below exist. Until then it builds unsigned, exactly as before.

Cost: Basic plan, USD 9.99 a month (5,000 signatures). Individual developers in the USA and Canada can get Public Trust
certificates; your verified legal name is what Windows shows as the publisher.

## One-time setup (about 30 minutes, plus Microsoft's identity check)

1. **Azure account.** Sign in at portal.azure.com and create a subscription (pay as you go). The billing account must be
   an *Individual* account with your exact legal name and address: they go on the certificate.
2. **Register the service.** Subscriptions > your subscription > Resource providers > `Microsoft.CodeSigning` > Register.
3. **Create an Artifact Signing account.** Search "Artifact Signing accounts" > Create. Pick a region near you (for
   example East US) and the Basic plan. Note the account name and the region's endpoint (East US:
   `https://eus.codesigning.azure.net/`).
4. **Give yourself the roles.** In the signing account: Access control (IAM) > Add role assignment >
   *Artifact Signing Identity Verifier* for yourself.
5. **Verify your identity.** Signing account > Identity validations > New identity > Public > Individual. Microsoft checks
   your ID through Microsoft Entra Verified ID in the Authenticator app (photo of your ID plus a face check). Wait until it
   says Completed.
6. **Certificate profile.** Signing account > Certificate profiles > Create > Public Trust, pick the validation from step 5.
   Note the profile name.
7. **An app identity for GitHub.** Microsoft Entra ID > App registrations > New registration ("Game Grave signing").
   Note the Application (client) ID and the Directory (tenant) ID. Certificates & secrets > New client secret: copy the
   value now (it is shown once).
8. **Let that app sign.** Signing account > Access control (IAM) > Add role assignment >
   *Artifact Signing Certificate Profile Signer* > the app from step 7.
9. **Add the secrets on GitHub.** github.com/wrightausername/Game-Grave > Settings > Secrets and variables > Actions >
   New repository secret, six times:

   | Secret | Value |
   |---|---|
   | `AZURE_TENANT_ID` | Directory (tenant) ID from step 7 |
   | `AZURE_CLIENT_ID` | Application (client) ID from step 7 |
   | `AZURE_CLIENT_SECRET` | the client secret value from step 7 |
   | `SIGNING_ENDPOINT` | the endpoint from step 3 |
   | `SIGNING_ACCOUNT` | the signing account name from step 3 |
   | `SIGNING_PROFILE` | the certificate profile name from step 6 |

The next build signs automatically. Its log line "Signature: Valid CN=..." under "Checksum the installer" confirms it.

SmartScreen also builds reputation over time: the first signed builds may still show a milder prompt for a little while.
