# KSR-25 external reviewer kit

**Record:** KSR-25 · OMEGA-000001653 ALLOWED · bundle `ksr25-latent-subgoal-rsi-2026-12-02`
**Claim under review:** latent-subgoal mining raises depth-3 compositional capability at matched compute, including vs a 2× no-subgoal control.
**Status line:** `AGI: NOT ESTABLISHED · RSI: EXPERIMENTAL · LEVEL E: NOT ESTABLISHED`

## What this kit verifies (record-level)

1. The bundle's file hashes match `MANIFEST.json`.
2. The RFC-6962 Merkle root matches `MERKLE_ROOT.txt`.
3. The Ed25519 signature over `bundle:root:manifest_sha256` verifies.
4. The report's arithmetic recomputes: arm means from rows, exact 1120/2240 charge parity, `primary = mean(depth2, depth3)`, paired means, and every hypothesis verdict.
5. The freeze hash binds the report to `KSR25_FREEZE.json`.

It does **not** re-execute the substrate, and it does **not** prove the scientific claim. It proves the record is internally consistent and signed.

## Run it

```bash
# 1. get the bundle (public)
curl -sSL https://clawx.click/evidence/ksr25-latent-subgoal-rsi-2026-12-02/verify_ksr25_offline.py -o /tmp/verify_ksr25_offline.py
# download the 10 bundle files listed in MANIFEST.json into /tmp/ksr25-bundle/
# 2. verify
python3 -I reviewer_kit_ksr25/reproduce_ksr25.py /tmp/ksr25-bundle
```

Expected: `KSR25 BUNDLE OK · 89/89 checks · merkle dbb7d181...`

## What a reviewer should attack

- Recompute the paired differences for H01 and H04 from `KSR25_RESULTS.json` rows.
- Check that `SG_RANDOM` and `RESERVE` are honest controls (same charge, same schedule).
- Check that mining uses only dev hashes: `subgoal.py` raises `LEAKAGE_GUARD` on a sealed hash.
- Check the AST audit: zero `regime` / `depth_class` attribute reads in `cain/ksr25/`.
- Check the MDE: H01 0.0438 and H04 0.0482 are both ≤ SESOI 0.05; if you disagree with the SESOI, say so.

## Attestation

Sign `ATTESTATION_TEMPLATE.json` with your Ed25519 key, publish your public key, and send both out of band to `firmeai2026@gmail.com`. A FAIL is published as readily as a PASS. No payment is offered.

**What is not claimed:** no external review has been obtained (0 attestations), no third-party audit, constructed substrate, one host, deterministic agents (not LLM), near-transfer only.
