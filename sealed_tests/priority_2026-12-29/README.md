# Priority record, 29 December 2026 (BSD through DPIT)

This folder holds the seal only: a SHA-256 manifest of two frozen files, and its OpenTimestamps proof.

| File in the manifest | Published here? |
|---|---|
| `BSD_ch2_DPIT_human_form_v1.md` | Yes. It is byte-identical to [`papers/1_reading-the-rank/checks/BSD_ch2_DPIT_human_form_v1.md`](../../papers/1_reading-the-rank/checks/BSD_ch2_DPIT_human_form_v1.md) (SHA-256 `0b0eb823…81b1`). |
| `CLAIMS_register_2026-12-29.md` | No. This is the author's private claims register. Only its hash is public, so its contents on 29 Dec 2026 can be proved later without publishing them now. |

To check the published file and the time of sealing:

```
cp ../../papers/1_reading-the-rank/checks/BSD_ch2_DPIT_human_form_v1.md .
sha256sum BSD_ch2_DPIT_human_form_v1.md     # compare with the first line of MANIFEST_sha256.txt
pip install opentimestamps-client
ots verify MANIFEST_sha256.txt.ots
```
