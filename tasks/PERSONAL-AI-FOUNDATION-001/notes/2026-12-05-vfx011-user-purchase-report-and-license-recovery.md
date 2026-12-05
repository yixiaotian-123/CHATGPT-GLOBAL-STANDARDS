# VFX-011 — User-reported purchase and license recovery

- Task ID: PERSONAL-AI-FOUNDATION-001
- ChatGPT Project: 全领域专家
- Date: 2026-12-05
- Related item: Premium Overlays Camera Viewfinder — HUD Camera Frame Motion Effects Pack
- VideoHive item ID: 46093184
- Related prior note: tasks/PERSONAL-AI-FOUNDATION-001/notes/2026-12-05-vfx011-ae-mogrt-readonly-inventory.md
- Branch: feat/personal-ai-foundation-001-2026-12-05
- Status: USER_PURCHASE_REPORTED / PURCHASE_EVIDENCE_NOT_CURRENTLY_AVAILABLE / OFFICIAL_PACKAGE_PROVENANCE_UNRESOLVED / COMMERCIAL_CLEARANCE_PENDING

## 1. User statement

The user explicitly stated that the identified template was purchased, but the purchase proof is no longer available.

Evidence classification:
- User's statement that they purchased the item: SOURCE_REPORTED.
- Purchase transaction, Envato account, exact license type, purchase date, purchase code and licensed end-product scope: UNVERIFIED.
- Do not relabel the user's statement as independently VERIFIED.
- Do not infer non-purchase or infringement from the missing receipt.

## 2. Reconciliation with the prior archive inspection

The inspected local ZIP matches the official VideoHive item identity by product name, author and package characteristics. However, the ZIP also contains a LookAE disclaimer stating learning/research-only use, no commercial use and a 24-hour deletion request.

This embedded disclaimer does not disprove that the user separately purchased the same VideoHive item. It does mean the provenance of this particular ZIP copy has not yet been tied to the user's reported official purchase. The most reliable recovery path is to locate the item in the user's Envato Market purchase history and, if available, re-download the official package and its license certificate.

Do not accuse the user of infringement. Do not treat the LookAE disclaimer as proof that the user never purchased the official item. Keep the source-copy provenance and purchase report as separate evidence questions.

## 3. Official Envato recovery paths

Official Envato Market support documentation states:

1. The Downloads page lists items purchased with the signed-in account. For the item, use Download → License Certificate and Purchase Code to retrieve the license details.
   - https://help.market.envato.com/hc/en-us/articles/202501014-How-do-I-download-my-purchased-items-from-Envato-Market
   - https://help.market.envato.com/hc/en-us/articles/202822600-Where-Is-My-Envato-Market-Purchase-Code

2. The license certificate contains the item name, license type, purchase date and purchase code; the purchase confirmation email may also contain a certificate link.
   - https://help.market.envato.com/hc/en-us/articles/202822600-Where-Is-My-Envato-Market-Purchase-Code

3. Invoices can be retrieved from Profile → Statements, with filters for date range, marketplace and transaction type.
   - https://help.market.envato.com/hc/en-us/articles/205604563-How-do-I-view-or-download-my-Envato-Market-invoice

4. If the item is absent from Downloads, first check whether the user is signed into the correct Envato account, including any alternate accounts.
   - https://help.market.envato.com/hc/en-us/articles/203039054-How-to-Contact-an-Envato-Market-Author

5. If account access is lost, Envato support may request the account name, current email, last item purchased and payment trace details. Payment identifiers should be supplied only directly to Envato support, never stored in this public Task Hub.
   - https://help.market.envato.com/hc/en-us/articles/204163534-How-can-I-regain-access-to-my-Envato-Market-account

## 4. Decision and controls

- Record purchase as SOURCE_REPORTED, not VERIFIED.
- Do not require immediate repurchase.
- Do not delete, move, rename or overwrite the two original local ZIP copies.
- Do not add the item to the formal asset index yet.
- Do not mark commercial rights cleared or use it in commercial output until the official purchase/license record and the applicable end-product scope are established.
- Do not install plugins or execute the AEP/MOGRT package during this rights-recovery stage.
- Preserve the existing local technical inventory and metadata CSV unchanged.
- Keep receipts, license certificates, purchase codes, payment details and account identifiers out of the PUBLIC Task Hub; only record non-sensitive verification status here.

## 5. Next action

Ask the user to sign in to the Envato Market account used for the purchase and check Downloads for VideoHive item 46093184 / Premiumilk. If present, download the License Certificate and Purchase Code and the official Main File(s). Then compare the official package with the inspected ZIP, confirm the license type and intended end-product/client scope, and only then continue controlled preview and AE/Premiere import testing.

If it is not listed, check other Envato accounts and the purchase confirmation email before contacting Envato support. Do not infer the purchase was invalid solely because the original receipt is missing.
