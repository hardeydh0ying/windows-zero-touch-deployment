# Windows 11 Zero-Touch Deployment (`autounattend.xml`)

Production-ready unattended Windows 11 installation templates designed for rapid, reproducible workstation and lab provisioning without manual OOBE (Out-of-Box Experience) prompts or Microsoft Account enforcement.

## Key Features
- **Hardware Bypass & Offline Provisioning:** Bypasses TPM 2.0/Secure Boot check blocks on legacy test hardware and enforces offline local account creation (`BypassNRO`).
- **Sequential Local Admin Provisioning:** Automatically configures deterministic local administrator accounts (`admin-01` through `admin-04`) with standardized password policies.
- **Bloatware & Telemetry Suppression:** Disables consumer app auto-installs, advertising IDs, and first-logon animation delays during the `oobeSystem` pass.
- **Rufus & Ventoy Compatible:** Drop-in root-directory deployment for USB installation media.

## Repository Structure
- `autounattend.xml` — Primary Windows 11 Pro unattended answer file (`amd64`).
- `scripts/post-install-hardening.ps1` — PowerShell post-provisioning script executed at first logon to configure power plans, disable sleep timeouts, and set execution policies.

## Usage Instructions
1. Download an official Windows 11 x64 ISO.
2. Flash the ISO to a USB drive using **Rufus** or **Ventoy**.
3. Copy `autounattend.xml` and the `scripts/` folder to the root directory of the bootable USB drive.
4. Before deploying in production, open `autounattend.xml` and replace all `CHANGE_ME_PASSWORD` placeholders with your organization's local administrator credentials.
5. Boot the target machine from USB; provisioning completes automatically to the desktop.

## Security Notice
Never commit plaintext production passwords or volume license keys to version control. Always sanitize credential blocks before pushing updates.
