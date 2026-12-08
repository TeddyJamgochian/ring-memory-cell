# pi-middle18 runner.
# Copied whole from C:\Users\Georg\wren-local\lab\pi_tilt_read\run_pi_tilt_read.py
# SHA-256 5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03.
# Copied blocks keep their source file, line range and SHA-256.
# Declared change (a): chi, dset and crossings use A0 in every phase.
# Declared change (b): full-Hessian nudge, uniform direction projected out, degeneracy stop.
# Declared change (c): arms are P3 and C(P3) under bond 18, plus the letter-0 control, P3 under bond 16.
# Declared change (d): symmetry residual is the largest gauge-invariant bond-angle gap under one map.
#   This is SAME.py best_gap without the minimum over maps.
# Declared change (e): bond-18 arms use the middle18 categories. The control uses the copied category_of.
# Declared change (f): letter 0 prints the bonds and cells carried by S and by (e, 1, 0, -1).
import base64, hashlib, itertools, os, re, sys, tarfile, time, types
import numpy as np

PRED = r'C:\Users\Georg\wren-local\PREDICTION_pi_middle18.md'
SEAL = r'C:\Users\Georg\wren-local\lab\pi_middle18\SEALED'
PRED_HASH = 'cf4a3b0638b853362ad38311dc691b8fb065208b71f3547d30554ac9eb4dc3e9'
DL = r'C:\Users\Georg\Downloads'
LAB = r'C:\Users\Georg\wren-local\lab\pi_middle18'
LOG = os.path.join(LAB, 'pi_middle18.log')
PHASES = os.path.join(LAB, 'pi_middle18_phases.jsonl')
OUT = r'C:\Users\Georg\wren-local\OUTCOME_pi_middle18.md'
HASH_PI_PRED = 'e49a3ace33ffe2df5fc5c45000be75e2778cb429ae3b0eda6dd00d44419d20a3'
HASH_PI_SCRIPT = '5eba512b3e869cc30d5b41a03301bb98c7b61442b49d9f1cef522d8817fc5d03'
HASH_PI_OUT = 'c64eec83cfcf68b6d0dc147042be819a5a7a5a8a93dc44f139bd14227f194b5f'
PI_PRED = r'C:\Users\Georg\wren-local\PREDICTION_pi_tilt_read.md'
PI_SCRIPT = r'C:\Users\Georg\wren-local\lab\pi_tilt_read\run_pi_tilt_read.py'
PI_OUT = r'C:\Users\Georg\wren-local\OUTCOME_pi_tilt_read.md'
RESTORE_PY = r'C:\Users\Georg\wren-local\restore_cycle.py'
RESTORE_OUT = r'C:\Users\Georg\wren-local\OUTCOME_restore_cycle.md'

# Source file: C:\Users\Georg\Downloads\drawing_card_v2.py
# Lines 1-167
# SHA-256 9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332
CARD_B64 = 'IiIiCmRyYXdpbmdfY2FyZF92Mi5weSAtLSB0aGUgZHJhd2luZywgaXRzIGNvbnZlbnRpb25zLCBhbmQgYSBzZWxmLXRlc3QuICBMb2FkZWQgaW4gbGV0dGVyIDAuClJlcGxhY2VzIGRyYXdpbmdfY2FyZC5weSAoZDFkZmUzYWIpLCB3aGljaCBzdGFuZHMgdW5lZGl0ZWQ6IHNraXBwZWQgY2hlY2tzIGFyZSBub3cgcmVwb3J0ZWQgYXMKU0tJUFBFRCBhbmQgbmV2ZXIgY291bnRlZCBhcyBwYXNzZWQsIGFuZCB0aGUgY2xvc2UtZW5lcmd5IGdyb3VuZCBpcyBhZGRlZCB0byBLTk9XTi4KU2VsZi1jb250YWluZWQ6IHJlYnVpbGRzIHRoZSBkcmF3aW5nIGZyb20gY29udmVudGlvbnMsIGRlcGVuZHMgb24gbm8gb3RoZXIgc2NyaXB0LgpQdXJlIE51bVB5OyBTY2lQeSBpcyBibG9ja2VkIGF0IGltcG9ydC4gIE5vIGNsb2NrLCBubyB0ZW1wZXJhdHVyZSwgbm8gc3RlcC4KRXZlcnkgY29udmVudGlvbiBiZWxvdyBpcyBvbmUgYWxyZWFkeSB1c2VkIGluIGEgcnVuOyB0aGUgc291cmNlIGlzIG5hbWVkIGJlc2lkZSBpdC4KMzA4YTFjMDIgdW5zdGVwcGVkLgoiIiIKaW1wb3J0IHN5cywgaGFzaGxpYiwgbnVtcHkgYXMgbnAKc3lzLm1ldGFfcGF0aC5pbnNlcnQoMCwgdHlwZSgiQmxrIiwgKCksIHsKICAgICJmaW5kX21vZHVsZSI6IGxhbWJkYSBzLCBuLCBwPU5vbmU6IChfIGZvciBfIGluICgpKS50aHJvdyhJbXBvcnRFcnJvcigpKSBpZiBuLnNwbGl0KCcuJylbMF0gPT0gInNjaXB5IiBlbHNlIE5vbmUsCiAgICAiZmluZF9zcGVjIjogbGFtYmRhIHMsIG4sIHA9Tm9uZSwgdD1Ob25lOiAoXyBmb3IgXyBpbiAoKSkudGhyb3coSW1wb3J0RXJyb3IoKSkgaWYgbi5zcGxpdCgnLicpWzBdID09ICJzY2lweSIgZWxzZSBOb25lfSkoKSkKCiMgLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLSB0aGUgbGF0dGljZQpMID0gMTI7IE5TID0gTCAqIEwKZGVmIHNpZCh4LCB5KTogcmV0dXJuICh4ICUgTCkgKyBMICogKHkgJSBMKQpkZWYgSF8oeCwgeSk6IHJldHVybiAyICogc2lkKHgsIHkpICAgICAgICAgICMgaW50ZXJsZWF2ZWQgbnVtYmVyaW5nIChtaW5lKTogSCh4LHkpID0gMnMKZGVmIFZfKHgsIHkpOiByZXR1cm4gMiAqIHNpZCh4LCB5KSArIDEgICAgICAjICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgVih4LHkpID0gMnMrMQpUTCwgSEQsIEEwID0gW10sIFtdLCBbXQpmb3IgeSBpbiByYW5nZShMKToKICAgIGZvciB4IGluIHJhbmdlKEwpOgogICAgICAgIFRMLmFwcGVuZChzaWQoeCwgeSkpOyBIRC5hcHBlbmQoc2lkKHggKyAxLCB5KSk7IEEwLmFwcGVuZCgwLjApICAgICAgICAgICMgSCh4LHkpCiAgICAgICAgVEwuYXBwZW5kKHNpZCh4LCB5KSk7IEhELmFwcGVuZChzaWQoeCwgeSArIDEpKTsgQTAuYXBwZW5kKG5wLnBpICogeCkgICAgIyBWKHgseSksIExhbmRhdQpUTCA9IG5wLmFycmF5KFRMKTsgSEQgPSBucC5hcnJheShIRCk7IEEwID0gbnAuYXJyYXkoQTApOyBOQiA9IGxlbihBMCkKQm0gPSBucC56ZXJvcygoTkIsIE5TKSk7IEJtW25wLmFyYW5nZShOQiksIEhEXSA9IDEuMDsgQm1bbnAuYXJhbmdlKE5CKSwgVExdID0gLTEuMApGQUNFID0gWyhIXyh4LCB5KSwgVl8oeCArIDEsIHkpLCBIXyh4LCB5ICsgMSksIFZfKHgsIHkpKSBmb3IgeSBpbiByYW5nZShMKSBmb3IgeCBpbiByYW5nZShMKV0KU0dOID0gbnAuYXJyYXkoWzEuLCAxLiwgLTEuLCAtMS5dKTsgTkYgPSBsZW4oRkFDRSkKRk0gPSBucC56ZXJvcygoTkIsIE5GKSkKZm9yIGYsIGJzIGluIGVudW1lcmF0ZShGQUNFKToKICAgIGZvciBrLCBiIGluIGVudW1lcmF0ZShicyk6IEZNW2IsIGZdICs9IFNHTltrXQpkZWYgY2VsbHh5KGMpOiByZXR1cm4gKGMgJSBMLCBjIC8vIEwpCmRlZiBib25kX25hbWUoYik6IHJldHVybiAoJ0goJWQsJWQpJyBpZiBiICUgMiA9PSAwIGVsc2UgJ1YoJWQsJWQpJykgJSBjZWxseHkoYiAvLyAyKQpkZWYgZmFjZXNfb2YoYik6IHJldHVybiBbYyBmb3IgYyBpbiByYW5nZShORikgaWYgYiBpbiBGQUNFW2NdXQpkZWYgZmFjZV9zaWduKGIsIGMpOiByZXR1cm4gZmxvYXQoU0dOW2xpc3QoRkFDRVtjXSkuaW5kZXgoYildKQoKIyBvdGhlciB3aW5kb3cncyBibG9jayBudW1iZXJpbmc6IEggPSB4ICsgMTJ5LCBWID0gMTQ0ICsgeCArIDEyeSwgdGhlaXIgc2l0ZSA9IG1pbmUgKyAoOCwgNikKZGVmIHRvX2Jsb2NrKGIpOgogICAgeCwgeSA9IGNlbGx4eShiIC8vIDIpOyB4cCwgeXAgPSAoeCArIDgpICUgTCwgKHkgKyA2KSAlIEwKICAgIHJldHVybiAoeHAgKyBMICogeXApIGlmIGIgJSAyID09IDAgZWxzZSAoMTQ0ICsgeHAgKyBMICogeXApCgojIC0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0gdGhlIGVuZXJneQpIX1BBUksgPSAwLjU7IE0gPSAxNgpkZWYgZjE2KHQpOiAgIHJldHVybiAoKDEgLSBucC5jb3ModCkpIC8gMikgKiogTQpkZWYgZjE2cCh0KTogIHUgPSAoMSAtIG5wLmNvcyh0KSkgLyAyOyByZXR1cm4gTSAqIHUgKiogKE0gLSAxKSAqIG5wLnNpbih0KSAvIDIKZGVmIGYxNnBwKHQpOgogICAgdSA9ICgxIC0gbnAuY29zKHQpKSAvIDIKICAgIHJldHVybiBNICogKE0gLSAxKSAqIHUgKiogKE0gLSAyKSAqIChucC5zaW4odCkgLyAyKSAqKiAyICsgTSAqIHUgKiogKE0gLSAxKSAqIG5wLmNvcyh0KSAvIDIKR0FURSA9IDE2ICAgICAgICAgICAgICAgICAgICAgICAjIG15IDE2ID0gSCg4LDApID0gdGhlaXIgNzYgPSBIKDQsNikKZGVmIHNldHRpbmcobmFtZSwgYT0wLjYwKToKICAgICIiInBhcmtlZDogQTAsIGV2ZXJ5IGJvbmQgY2hhcmdlZC4gICBvcGVuX2dhdGU6IEFbMTZdIC09IGEsIGJvbmQgMTYgYXQgbG9jYWwgSCA9IDAuCiAgICAgICBjbG9zZTogQVsxNl0gLT0gYSwgZXZlcnkgYm9uZCBjaGFyZ2VkIChnYXRlIHJlc3RvcmVkLCB0aWx0IG9uKS4gICAgICAgICAgKGNsb2NrLCBzdGVwIDIpIiIiCiAgICBBID0gQTAuY29weSgpOyB3ID0gbnAub25lcyhOQikKICAgIGlmIG5hbWUgaW4gKCdvcGVuX2dhdGUnLCAnY2xvc2UnKTogQVtHQVRFXSAtPSBhCiAgICBpZiBuYW1lID09ICdvcGVuX2dhdGUnOiB3W0dBVEVdID0gMC4wCiAgICBpZiBuYW1lIG5vdCBpbiAoJ3BhcmtlZCcsICdvcGVuX2dhdGUnLCAnY2xvc2UnKTogcmFpc2UgVmFsdWVFcnJvcihuYW1lKQogICAgcmV0dXJuIEEsIHcKZGVmIHdyYXAoeCk6IHJldHVybiAoeCArIG5wLnBpKSAlICgyICogbnAucGkpIC0gbnAucGkKZGVmIHJhdyhwaCwgQSk6IHJldHVybiBwaCBAIEJtLlQgLSBBICAgICAgICAgICAgICAgICAgICAgICMgcmF3IHRoZXRhX2IgPSBwaGlfSEQgLSBwaGlfVEwgLSBBX2IKZGVmIGVuZXJneShwaCwgQSwgdyk6CiAgICB0ID0gcmF3KHBoLCBBKTsgcmV0dXJuIGZsb2F0KG5wLnN1bSgtbnAuY29zKHQpICsgSF9QQVJLICogdyAqIGYxNih0KSkpCmRlZiBncmFkKHBoLCBBLCB3KToKICAgIHQgPSByYXcocGgsIEEpOyByZXR1cm4gKG5wLnNpbih0KSArIEhfUEFSSyAqIHcgKiBmMTZwKHQpKSBAIEJtCmRlZiBoZXNzKHBoLCBBLCB3KToKICAgIHQgPSByYXcocGgsIEEpOyBrID0gbnAuY29zKHQpICsgSF9QQVJLICogdyAqIGYxNnBwKHQpOyByZXR1cm4gQm0uVCBAIChrWzosIE5vbmVdICogQm0pCmRlZiBjaGkocGgsIEEpOiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAjIHJvdW5kZWQgd3JhcHBlZCBmYWNlIHN1bSAvIHBpICAgKHJhY2UgZmlsZSkKICAgIHJldHVybiBucC5yaW50KCh3cmFwKHJhdyhwaCwgQSkpIEAgRk0pIC8gbnAucGkpLmFzdHlwZShpbnQpCmRlZiBmYWNlX3N1bXMocGgsIEEpOiByZXR1cm4gKHdyYXAocmF3KHBoLCBBKSkgQCBGTSkgLyBucC5waSAgICMgYmVmb3JlIHJvdW5kaW5nCmRlZiBtYXJnaW4oYSk6IHJldHVybiAwLjUgLSBhIC8gbnAucGkgICAgICAgICAgICAgICAgICAgICAjIGZhY2VzIG9mIHRoZSB0aWx0ZWQgYm9uZCAgIChOT1RFX2tpbmRsaW5nKQpkZWYgaW5kZXhfemVybyhwaCwgQSwgdywgdG9sPTFlLTkpOgogICAgZXYgPSBucC5saW5hbGcuZWlndmFsc2goaGVzcyhwaCwgQSwgdykpOyByZXR1cm4gaW50KChldiA8IC10b2wpLnN1bSgpKSwgaW50KChucC5hYnMoZXYpIDw9IHRvbCkuc3VtKCkpCmRlZiBidWZmZXJfaGFzaChwaCk6IHJldHVybiBoYXNobGliLnNoYTI1NihucC5hc2NvbnRpZ3VvdXNhcnJheShwaCwgZHR5cGU9bnAuZmxvYXQ2NCkudG9ieXRlcygpKS5oZXhkaWdlc3QoKQpGUkVFID0gbnAuYXJhbmdlKDEsIE5TKSAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIyBzaXRlIDAgZnJvemVuIGF0IHRoZSBMT0FERUQgc3RhdGUncyBvd24gcGhpXzAKCiMgLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLSBwaW5zLCBsYW1iZGEsIHBsYWNlbWVudApkZWYgbGFtKHBoLCBBLCB3LCBiKToKICAgICIiImxhbWJkYSA9IC0oYi5nKS8oYi5iKSBvbiB0aGUgZnJlZSBibG9jayA9IChnX1RMIC0gZ19IRCkvMi4gIEZSRUUtRkxPVyBjb252ZW50aW9uOgogICAgICAgbGFtYmRhID4gMCBtZWFucyBmcmVlIGZsb3cgd291bGQgUkFJU0UgYidzIHJhdyBsaWZ0LiAgQXQgYSBjb25zdHJhaW5lZCByZXN0IGxhbWJkYSA9IC1kRS9kcy4KICAgICAgIChzaWduIGxpbmUgc2V0IGZvciB0aGUgYm9uZC0yMCBwaW47IHVzZWQgaW4gT1VUQ09NRV9saXBfaGVpZ2h0LikgIFRoZSBwaW4ncyBvd24gZm9yY2UgaXMgLWxhbWJkYS4iIiIKICAgIGJmID0gQm1bYiwgRlJFRV07IGcgPSBncmFkKHBoLCBBLCB3KVtGUkVFXTsgcmV0dXJuIGZsb2F0KC0oYmYgQCBnKSAvIChiZiBAIGJmKSkKZGVmIHBsYWNlKHBoLCBBLCBiLCBzX3JhZCk6CiAgICAiIiJDYXJkIGRlZmF1bHQgcGxhY2VtZW50OiB0aGUgbWluaW1hbC1ub3JtIG1vdmUgb250byByYXcgdGhldGFfYiA9IHMsIC0rZGVsdGEvMiBvbiBiJ3MgdHdvIGVuZAogICAgICAgc2l0ZXMuICBBIGZpbGUgdGhhdCBtb3ZlcyB0aGUgc2l0ZXMgYW55IG90aGVyIHdheSBtdXN0IHNheSBzby4iIiIKICAgIGJmID0gQm1bYiwgRlJFRV07IHEgPSBwaC5jb3B5KCk7IHFbRlJFRV0gKz0gKHNfcmFkIC0gZmxvYXQoQm1bYl0gQCBwaCAtIEFbYl0pKSAqIGJmIC8gKGJmIEAgYmYpCiAgICByZXR1cm4gcQoKIyAtLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tIHdpbmRpbmdzIGFuZCBsb29wcwpkZWYgd2luZChiLCBrKToKICAgICIiImNoaSBjaGFuZ2UgZnJvbSB3aW5kaW5nIGJvbmQgYiBieSBrOiAtMmsqc19iYyBvbiBlYWNoIG9mIGl0cyB0d28gZmFjZXMuICBMaWZ0IFVQIHRocm91Z2ggcGkgPSBrID0gKzEuIiIiCiAgICB2ID0gbnAuemVyb3MoTkYsIGludCkKICAgIGZvciBjIGluIGZhY2VzX29mKGIpOiB2W2NdIC09IDIgKiBrICogaW50KGZhY2Vfc2lnbihiLCBjKSkKICAgIHJldHVybiB2CmRlZiBsb29wcyhwaCk6CiAgICAiIiJjZW5zdXMgbG9vcCB3aW5kaW5nczogd3JhcHBlZCBTSVRFLXBoYXNlIGRpZmZlcmVuY2VzLCBubyBBLCAxMiByb3dzIGFuZCAxMiBjb2x1bW5zLiIiIgogICAgd3ggPSBbaW50KG5wLnJpbnQoc3VtKHdyYXAocGhbc2lkKHggKyAxLCB5KV0gLSBwaFtzaWQoeCwgeSldKSBmb3IgeCBpbiByYW5nZShMKSkgLyAoMiAqIG5wLnBpKSkpIGZvciB5IGluIHJhbmdlKEwpXQogICAgd3kgPSBbaW50KG5wLnJpbnQoc3VtKHdyYXAocGhbc2lkKHgsIHkgKyAxKV0gLSBwaFtzaWQoeCwgeSldKSBmb3IgeSBpbiByYW5nZShMKSkgLyAoMiAqIG5wLnBpKSkpIGZvciB4IGluIHJhbmdlKEwpXQogICAgcmV0dXJuIHd4LCB3eQoKIyAtLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tIGtub3duIHN0YXRlcyAoc2hpcHBlZCkKQklUID0gWzksIDEwLCAxNDEsIDE0Ml07IFRIUkVFID0gWzgsIDksIDEwLCAxNDAsIDE0MSwgMTQyXQpLTk9XTiA9IHsgICAjIG5hbWU6IChmaWxlLCBidWZmZXIgcHJlZml4LCBzZXR0aW5nLCBFLCBkaWZmZXJlbmNlIHNldCkKICAnZ3JvdW5kJzogICAgKCdHUk9VTkRfY2hpcmFsQV9IMDUubnB5JywgICAgICAgICcwZGFiY2ZjMmU5N2Q0ZmQ4JywgJ3BhcmtlZCcsIC0yMDMuNjQ2NzUyOTgxNzE5MjMsIFtdKSwKICAnY2xvc2VfMngyJzogKCdDTE9TRV9yZXN0XzJ4Ml90MDYwLm5weScsICAgICAgICcyOTk4ODgxYWY5MzU1MTkxJywgJ2Nsb3NlJywgIC0xOTkuODY4NTE1MzIyNDAyMTIsIEJJVCksCiAgJ2Nsb3NlXzN4Mic6ICgnQ0xPU0VfcmVzdF8zeDJfdDA2MC5ucHknLCAgICAgICAnODJiYzBkY2RhZGEwODljNCcsICdjbG9zZScsICAtMjAwLjI0NDA1MjE2NTM5NDU1LCBUSFJFRSksCiAgJ29wZW5fM3gyJzogICgnTElQX2RlcGFydHVyZV8zeDJfdDA2MC5ucHknLCAgICAnODE2M2FiYWQyOWUwYWZlMycsICdvcGVuX2dhdGUnLCAtMjAwLjI0NDA1NzQxOTYxMTM4LCBUSFJFRSksCiAgJ2Nsb3NlX2dyb3VuZCc6ICgnR1JPVU5EX2Nsb3NlX3QwNjAubnB5JywgICAgICAnN2QwODcyYTk0MmQzZTI1MCcsICdjbG9zZScsICAtMjAzLjE2Mjg2MjcyOTk5NzU2LCBbXSksCn0KX2NoaUEgPSBOb25lCmRlZiBjaGlBKHBhdGg9J0dST1VORF9jaGlyYWxBX0gwNS5ucHknKToKICAgIGdsb2JhbCBfY2hpQQogICAgaWYgX2NoaUEgaXMgTm9uZTogX2NoaUEgPSBjaGkobnAubG9hZChwYXRoKSwgQTApCiAgICByZXR1cm4gX2NoaUEKZGVmIGRzZXQocGgsIEEpOiBjID0gY2hpKHBoLCBBKTsgYSA9IGNoaUEoKTsgcmV0dXJuIFtpbnQoaykgZm9yIGsgaW4gcmFuZ2UoTkYpIGlmIGNba10gIT0gYVtrXV0KCiMgLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLSBzZWxmLXRlc3QKZGVmIHNlbGZ0ZXN0KGZvbGRlcj0nLicpOgogICAgIiIiUmV0dXJucyAobmFtZSwgJ1BBU1MnfCdGQUlMJ3wnU0tJUCcpLiAgQSBjaGVjayB3aG9zZSBhcnJheSBpcyBhYnNlbnQgaXMgU0tJUCwgbmV2ZXIgUEFTUy4iIiIKICAgIGltcG9ydCBvcwogICAgb3V0ID0gW10KICAgIGRlZiBvayhuYW1lLCBjb25kKTogb3V0LmFwcGVuZCgobmFtZSwgJ1BBU1MnIGlmIGNvbmQgZWxzZSAnRkFJTCcpKTsgcmV0dXJuIGNvbmQKICAgIGRlZiBza2lwKG5hbWUpOiBvdXQuYXBwZW5kKChuYW1lLCAnU0tJUCcpKQogICAgb2soJ2V2ZXJ5IGJvbmQgaW4gZXhhY3RseSB0d28gZmFjZXMsIG9wcG9zaXRlIHNpZ25zJywKICAgICAgIGFsbChsZW4oZmFjZXNfb2YoYikpID09IDIgYW5kIHN1bShmYWNlX3NpZ24oYiwgYykgZm9yIGMgaW4gZmFjZXNfb2YoYikpID09IDAgZm9yIGIgaW4gcmFuZ2UoTkIpKSkKICAgIG9rKCdib25kIDE2ID0gSCg4LDApLCBmYWNlcyBbOCwxNDBdJywgIGJvbmRfbmFtZSgxNikgPT0gJ0goOCwwKScgYW5kIGZhY2VzX29mKDE2KSA9PSBbOCwgMTQwXSkKICAgIG9rKCdib25kIDE4ID0gSCg5LDApLCBmYWNlcyBbOSwxNDFdJywgIGJvbmRfbmFtZSgxOCkgPT0gJ0goOSwwKScgYW5kIGZhY2VzX29mKDE4KSA9PSBbOSwgMTQxXSkKICAgIG9rKCdib25kIDIwID0gSCgxMCwwKSwgZmFjZXMgWzEwLDE0Ml0nLCBib25kX25hbWUoMjApID09ICdIKDEwLDApJyBhbmQgZmFjZXNfb2YoMjApID09IFsxMCwgMTQyXSkKICAgIG9rKCdibG9jayBudW1iZXJpbmc6IG15IDE2IC0+IHRoZWlyIDc2LCBteSAyMCAtPiB0aGVpciA3OCcsIHRvX2Jsb2NrKDE2KSA9PSA3NiBhbmQgdG9fYmxvY2soMjApID09IDc4KQogICAgb2soJ3JhdyB0aGV0YV8xNiA9IHBoaV85IC0gcGhpXzggLSBBXzE2JywgVExbMTZdID09IDggYW5kIEhEWzE2XSA9PSA5KQogICAgb2soJ21hcmdpbnMgMC41IC0gYS9waScsIG5wLmFsbGNsb3NlKFttYXJnaW4oYSkgZm9yIGEgaW4gKDAuNjAsIDAuNzAsIDAuOTAsIDEuMjApXSwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICBbMC4zMDkwMTQwNywgMC4yNzcxODMwOCwgMC4yMTM1MjExMCwgMC4xMTgwMjgxNF0sIGF0b2w9MWUtOCkpCiAgICBjd2QgPSBvcy5nZXRjd2QoKTsgb3MuY2hkaXIoZm9sZGVyKQogICAgdHJ5OgogICAgICAgIGhhdmVfZ3JvdW5kID0gb3MucGF0aC5leGlzdHMoS05PV05bJ2dyb3VuZCddWzBdKQogICAgICAgIGZvciBubSwgKGYsIHByZSwgc3QsIEUsIGRzKSBpbiBLTk9XTi5pdGVtcygpOgogICAgICAgICAgICBuYW1lcyA9IFsnJXM6IGJ1ZmZlciAlcycgJSAobm0sIHByZSksICclczogRSAlLjE0ZicgJSAobm0sIEUpLCAnJXM6IHNldCAlcycgJSAobm0sIGRzKSwKICAgICAgICAgICAgICAgICAgICAgJyVzOiByZXN0LCBpbmRleCAwLCBvbmUgemVybyBtb2RlJyAlIG5tXQogICAgICAgICAgICBpZiBub3QgKG9zLnBhdGguZXhpc3RzKGYpIGFuZCBoYXZlX2dyb3VuZCk6CiAgICAgICAgICAgICAgICBmb3IgbiBpbiBuYW1lczogc2tpcChuKQogICAgICAgICAgICAgICAgY29udGludWUKICAgICAgICAgICAgWCA9IG5wLmxvYWQoZik7IEEsIHcgPSBzZXR0aW5nKHN0KQogICAgICAgICAgICBvayhuYW1lc1swXSwgYnVmZmVyX2hhc2goWClbOjE2XSA9PSBwcmUpCiAgICAgICAgICAgIG9rKG5hbWVzWzFdLCBhYnMoZW5lcmd5KFgsIEEsIHcpIC0gRSkgPCAxZS05KQogICAgICAgICAgICBvayhuYW1lc1syXSwgZHNldChYLCBBKSA9PSBkcykKICAgICAgICAgICAgb2sobmFtZXNbM10sIG5wLmFicyhncmFkKFgsIEEsIHcpW0ZSRUVdKS5tYXgoKSA8IDFlLTkgYW5kIGluZGV4X3plcm8oWCwgQSwgdykgPT0gKDAsIDEpKQogICAgICAgIGNvbXAgPSBbJ2dyb3VuZCAtPiAyeDIgPSB3aW5kKDE4LC0xKSArIHdpbmQoMjAsKzEpJywgJzJ4MiAtPiAzeDIgPSB3aW5kKDE2LCsxKScsCiAgICAgICAgICAgICAgICAnY2xvc2UgMngyIHJhdyB0aGV0YV8xNiA9IC0yNDEuNDg2MjA5MjczNjMwNDQgZGVnJywgJ2Nsb3NlIDN4MiByYXcgdGhldGFfMTYgPSAtODguNjc1OTU5MDQ0Mzg0OSBkZWcnLAogICAgICAgICAgICAgICAgJ2xvb3BzOiAyeDIgYWxsIHplcm8sIDN4MiB3eChyb3cgMCkgPSAtMSddCiAgICAgICAgaWYgaGF2ZV9ncm91bmQgYW5kIG9zLnBhdGguZXhpc3RzKEtOT1dOWydjbG9zZV8yeDInXVswXSkgYW5kIG9zLnBhdGguZXhpc3RzKEtOT1dOWydjbG9zZV8zeDInXVswXSk6CiAgICAgICAgICAgIEEsIHcgPSBzZXR0aW5nKCdjbG9zZScpOyBQID0gbnAubG9hZChLTk9XTlsnY2xvc2VfMngyJ11bMF0pOyBRID0gbnAubG9hZChLTk9XTlsnY2xvc2VfM3gyJ11bMF0pCiAgICAgICAgICAgIGcgPSBjaGkobnAubG9hZChLTk9XTlsnZ3JvdW5kJ11bMF0pLCBBMCkKICAgICAgICAgICAgb2soY29tcFswXSwgbnAuYXJyYXlfZXF1YWwoY2hpKFAsIEEpIC0gZywgd2luZCgxOCwgLTEpICsgd2luZCgyMCwgKzEpKSkKICAgICAgICAgICAgb2soY29tcFsxXSwgbnAuYXJyYXlfZXF1YWwoY2hpKFEsIEEpIC0gY2hpKFAsIEEpLCB3aW5kKDE2LCArMSkpKQogICAgICAgICAgICBvayhjb21wWzJdLCBhYnMobnAuZGVncmVlcyhyYXcoUCwgQSlbMTZdKSAtICgtMjQxLjQ4NjIwOTI3MzYzMDQ0KSkgPCAxZS05KQogICAgICAgICAgICBvayhjb21wWzNdLCBhYnMobnAuZGVncmVlcyhyYXcoUSwgQSlbMTZdKSAtICgtODguNjc1OTU5MDQ0Mzg0OSkpIDwgMWUtOSkKICAgICAgICAgICAgb2soY29tcFs0XSwgbG9vcHMoUCkgPT0gKFswXSAqIDEyLCBbMF0gKiAxMikgYW5kIGxvb3BzKFEpWzBdWzBdID09IC0xIGFuZCBzdW0obWFwKGFicywgbG9vcHMoUSlbMF1bMTpdKSkgPT0gMCkKICAgICAgICBlbHNlOgogICAgICAgICAgICBmb3IgbiBpbiBjb21wOiBza2lwKG4pCiAgICBmaW5hbGx5OgogICAgICAgIG9zLmNoZGlyKGN3ZCkKICAgIHJldHVybiBvdXQKCmlmIF9fbmFtZV9fID09ICdfX21haW5fXyc6CiAgICByZXMgPSBzZWxmdGVzdChzeXMuYXJndlsxXSBpZiBsZW4oc3lzLmFyZ3YpID4gMSBlbHNlICcuJykKICAgIGZvciBuLCByIGluIHJlczogcHJpbnQoJyUtNXMgJXMnICUgKHIsIG4pKQogICAgUF8sIEZfLCBTXyA9IChzdW0oMSBmb3IgXywgciBpbiByZXMgaWYgciA9PSBrKSBmb3IgayBpbiAoJ1BBU1MnLCAnRkFJTCcsICdTS0lQJykpCiAgICBwcmludCgnJWQgUEFTUywgJWQgRkFJTCwgJWQgU0tJUFBFRCcgJSAoUF8sIEZfLCBTXykpCiAgICBwcmludCgnQUxMIFBBU1MnIGlmIEZfID09IDAgYW5kIFNfID09IDAgZWxzZSAoJ05PIEZBSUxVUkVTLCAlZCBTS0lQUEVEIC0tIG5vdCBhbGwgcGFzc2VkJyAlIFNfIGlmIEZfID09IDAgZWxzZSAnU09NRSBGQUlMJykpCg=='

# Source file: C:\Users\Georg\Downloads\SAME.py
# Lines 1-164
# SHA-256 93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b
SAME_B64 = 'IiIiU0FNRS5weSAtLSB3aGF0IFJFU1QgYW5kIFNBTUUgbWVhbiBvbiB0aGlzIGRyYXdpbmcsIGFuZCBub3RoaW5nIGVsc2UuCkxvYWRzIGRyYXdpbmdfY2FyZF92Mi5weSBhbmQgbm8gYXJyYXkuICBQdXJlIE51bVB5ICh0aGUgY2FyZCBibG9ja3MgU2NpUHkpLiAgVCA9IDAuICBObyBjbG9jay4KClJFU1QgICBJbiB0aGUgY2FyZCdzIHBhcmtlZCBzZXR0aW5nIChBMCwgZXZlcnkgYm9uZCBjaGFyZ2VkLCBIID0gMC41KTogfGRFL2RwaGl8IDwgMWUtOSBhdCBldmVyeQogICAgICAgc2l0ZSBleGNlcHQgc2l0ZSAwOyBIZXNzaWFuIGluZGV4IDA7IGV4YWN0bHkgb25lIGVpZ2VudmFsdWUgd2l0aCB8bGFtYmRhfCA8PSAxZS05LgoKU0FNRSAgIHxkRXwgPCAxZS05LCBhbmQgb25lIG9mIHRoZSBzeW1tZXRyeSBtYXBzIGJlbG93IGNhcnJpZXMgb25lIHN0YXRlIG9udG8gdGhlIG90aGVyIHdpdGggZXZlcnkKICAgICAgIGdhdWdlLWludmFyaWFudCBib25kIGFuZ2xlIHdpdGhpbiAxZS00IGRlZ3JlZXMuICBPdmVyIGEgbGlzdCwgY2xhc3NlcyBhcmUgdGhlIGNvbm5lY3RlZAogICAgICAgY29tcG9uZW50cyBvZiBTQU1FLgoKTUFQUyAgIEZvciBldmVyeSBncmFwaCBhdXRvbW9ycGhpc20gc2lnbWEgb2YgdGhlIDEyIHggMTIgdG9ydXMgKDE0NCB0cmFuc2xhdGlvbnMgeCB0aGUgOCBlbGVtZW50cyBvZgogICAgICAgdGhlIHNxdWFyZSdzIHBvaW50IGdyb3VwKSBhbmQgZXZlcnkgZXBzIGluIHsrMSwgLTF9OgogICAgICAgICAgIHBoaSdbc2lnbWEocyldID0gZXBzICogcGhpW3NdICsgY2hpW3NpZ21hKHMpXQogICAgICAgd2l0aCB0aGUgZ2F1Z2UgZml4IGNoaSBzb2x2ZWQgb24gYSBzcGFubmluZyB0cmVlIGZyb20sIGZvciBldmVyeSBib25kIGIgPSAoaSAtPiBqKSBhbmQgaXRzCiAgICAgICBpbWFnZSBiJyBqb2luaW5nIHNpZ21hKGkpLCBzaWdtYShqKSB3aXRoIG9yaWVudGF0aW9uIG8gPSArLTEsCiAgICAgICAgICAgY2hpW3NpZ21hIGpdIC0gY2hpW3NpZ21hIGldID0gbyAqIEEwW2InXSAtIGVwcyAqIEEwW2JdICAgICAgKG1vZCAyIHBpKQogICAgICAgYW5kIHRoZW4gY2hlY2tlZCBvbiBhbGwgMjg4IGJvbmRzLiAgVW5kZXIgYSBtYXAgdGhlIGdhdWdlLWludmFyaWFudCBib25kIGFuZ2xlcyBtb3ZlIGFzIGEKICAgICAgIHNpZ25lZCBwZXJtdXRhdGlvbiwgdGhldGEnW2InXSA9IG8gKiBlcHMgKiB0aGV0YVtiXS4gIEEgbWFwIHdob3NlIGZpeCBmYWlscyB0aGUgY2hlY2sgaXMKICAgICAgIHJlamVjdGVkLCBuZXZlciBrZXB0LgoKUnVuIGRpcmVjdGx5OiByZWJ1aWxkcyB0aGUgbWFwcyBhbmQgdGVzdHMgZXZlcnkga2VwdCBtYXAgb24gOCByYW5kb20gZmllbGRzIGluIHRoZSBwYXJrZWQgc2V0dGluZy4KIiIiCmltcG9ydCBudW1weSBhcyBucAppbXBvcnQgZHJhd2luZ19jYXJkX3YyIGFzIEQKCkwsIE5TLCBOQiA9IEQuTCwgRC5OUywgRC5OQgpBMCA9IEQuQTAKQVAsIFdQID0gRC5zZXR0aW5nKCdwYXJrZWQnKQpUT0xfRSwgVE9MX0RFRywgVE9MX0csIFRPTF9FViA9IDFlLTksIDFlLTQsIDFlLTksIDFlLTkKRDQgPSB7J2UnOiAoKDEsIDApLCAoMCwgMSkpLCAncjkwJzogKCgwLCAtMSksICgxLCAwKSksICdyMTgwJzogKCgtMSwgMCksICgwLCAtMSkpLCAncjI3MCc6ICgoMCwgMSksICgtMSwgMCkpLAogICAgICAnbXgnOiAoKC0xLCAwKSwgKDAsIDEpKSwgJ215JzogKCgxLCAwKSwgKDAsIC0xKSksICdtZCc6ICgoMCwgMSksICgxLCAwKSksICdtYSc6ICgoMCwgLTEpLCAoLTEsIDApKX0KX1hZID0gbnAuYXJyYXkoW1tzICUgTCwgcyAvLyBMXSBmb3IgcyBpbiByYW5nZShOUyldKQpfS0VZID0ge30KZm9yIF9iIGluIHJhbmdlKE5CKToKICAgIF9pLCBfaiA9IGludChELlRMW19iXSksIGludChELkhEW19iXSk7IF9LRVlbKG1pbihfaSwgX2opLCBtYXgoX2ksIF9qKSldID0gX2IKCgpkZWYgdGhldGEocGgpOgogICAgIiIiR2F1Z2UtaW52YXJpYW50IGJvbmQgYW5nbGVzLCB3cmFwcGVkIHRvIFstcGksIHBpKS4iIiIKICAgIHJldHVybiBELndyYXAoRC5yYXcocGgsIEEwKSkKCgpkZWYgYnVpbGQoTSwgdCwgZXBzKToKICAgICIiIk9uZSBtYXAsIG9yIE5vbmUgaWYgc2lnbWEgaXMgbm90IGEgZ3JhcGggYXV0b21vcnBoaXNtLiAgUmV0dXJucyBpdHMgc2l0ZSBtYXAsIGJvbmQgbWFwLAogICAgb3JpZW50YXRpb25zLCBzaWduLCBnYXVnZSBmaXggYW5kIHRoZSBsYXJnZXN0IGdhdWdlLWZpeCByZXNpZHVhbCBvdmVyIDI4OCBib25kcy4iIiIKICAgIHN4ID0gKF9YWSBAIG5wLmFycmF5KE0pLlQgKyBucC5hcnJheSh0KSkgJSBMCiAgICBzaWcgPSBzeFs6LCAwXSArIEwgKiBzeFs6LCAxXQogICAgaWYgbGVuKHNldChzaWcudG9saXN0KCkpKSAhPSBOUzoKICAgICAgICByZXR1cm4gTm9uZQogICAgYnAgPSBucC5lbXB0eShOQiwgaW50KTsgbyA9IG5wLmVtcHR5KE5CKQogICAgZm9yIGIgaW4gcmFuZ2UoTkIpOgogICAgICAgIGkyLCBqMiA9IGludChzaWdbRC5UTFtiXV0pLCBpbnQoc2lnW0QuSERbYl1dKQogICAgICAgIGsgPSBfS0VZLmdldCgobWluKGkyLCBqMiksIG1heChpMiwgajIpKSkKICAgICAgICBpZiBrIGlzIE5vbmU6CiAgICAgICAgICAgIHJldHVybiBOb25lCiAgICAgICAgYnBbYl0gPSBrOyBvW2JdID0gMS4wIGlmIChELlRMW2tdID09IGkyIGFuZCBELkhEW2tdID09IGoyKSBlbHNlIC0xLjAKICAgIHZhbCA9IG8gKiBBMFticF0gLSBlcHMgKiBBMAogICAgYWRqID0gW1tdIGZvciBfIGluIHJhbmdlKE5TKV0KICAgIGZvciBiIGluIHJhbmdlKE5CKToKICAgICAgICBpMiwgajIgPSBpbnQoc2lnW0QuVExbYl1dKSwgaW50KHNpZ1tELkhEW2JdXSkKICAgICAgICBhZGpbaTJdLmFwcGVuZCgoajIsIHZhbFtiXSkpOyBhZGpbajJdLmFwcGVuZCgoaTIsIC12YWxbYl0pKQogICAgY2hpID0gbnAuZnVsbChOUywgbnAubmFuKTsgY2hpWzBdID0gMC4wOyBzdGFjayA9IFswXQogICAgd2hpbGUgc3RhY2s6CiAgICAgICAgdSA9IHN0YWNrLnBvcCgpCiAgICAgICAgZm9yIHYsIGQgaW4gYWRqW3VdOgogICAgICAgICAgICBpZiBucC5pc25hbihjaGlbdl0pOgogICAgICAgICAgICAgICAgY2hpW3ZdID0gRC53cmFwKGNoaVt1XSArIGQpOyBzdGFjay5hcHBlbmQodikKICAgIHJlc2lkID0gZmxvYXQobnAuYWJzKEQud3JhcChjaGlbc2lnW0QuSERdXSAtIGNoaVtzaWdbRC5UTF1dIC0gdmFsKSkubWF4KCkpCiAgICByZXR1cm4gZGljdChzaWc9c2lnLCBicD1icCwgbz1vLCBlcHM9ZXBzLCBjaGk9Y2hpLCByZXNpZD1yZXNpZCkKCgpfQ0FDSEUgPSB7fQoKCmRlZiBtYXBzKCk6CiAgICAiIiJBbGwga2VwdCBtYXBzLCB0aGVpciBuYW1lcyAocG9pbnQtZ3JvdXAgZWxlbWVudCwgdHgsIHR5LCBlcHMpLCB0aGUgcmVqZWN0ZWQgbGlzdCwgYW5kIHRoZQogICAgc2lnbmVkLXBlcm11dGF0aW9uIHRhYmxlcyBQSU5WLCBTR04gd2l0aCB0aGV0YShpbWFnZSlbYiddID0gU0dOW2csIGInXSAqIHRoZXRhW1BJTlZbZywgYiddXS4iIiIKICAgIGlmIG5vdCBfQ0FDSEU6CiAgICAgICAga2VwdCwgbmFtZXMsIHJlamVjdGVkID0gW10sIFtdLCBbXQogICAgICAgIGZvciBubSwgTSBpbiBENC5pdGVtcygpOgogICAgICAgICAgICBmb3IgdHggaW4gcmFuZ2UoTCk6CiAgICAgICAgICAgICAgICBmb3IgdHkgaW4gcmFuZ2UoTCk6CiAgICAgICAgICAgICAgICAgICAgZm9yIGVwcyBpbiAoKzEsIC0xKToKICAgICAgICAgICAgICAgICAgICAgICAgZyA9IGJ1aWxkKE0sICh0eCwgdHkpLCBlcHMpCiAgICAgICAgICAgICAgICAgICAgICAgIGlmIGcgaXMgTm9uZSBvciBnWydyZXNpZCddID4gVE9MX0c6CiAgICAgICAgICAgICAgICAgICAgICAgICAgICByZWplY3RlZC5hcHBlbmQoKG5tLCB0eCwgdHksIGVwcykpOyBjb250aW51ZQogICAgICAgICAgICAgICAgICAgICAgICBrZXB0LmFwcGVuZChnKTsgbmFtZXMuYXBwZW5kKChubSwgdHgsIHR5LCBlcHMpKQogICAgICAgIFBJTlYgPSBucC5lbXB0eSgobGVuKGtlcHQpLCBOQiksIGludCk7IFNHTiA9IG5wLmVtcHR5KChsZW4oa2VwdCksIE5CKSkKICAgICAgICBmb3IgbiwgZyBpbiBlbnVtZXJhdGUoa2VwdCk6CiAgICAgICAgICAgIFBJTlZbbiwgZ1snYnAnXV0gPSBucC5hcmFuZ2UoTkIpOyBTR05bbiwgZ1snYnAnXV0gPSBnWydvJ10gKiBnWydlcHMnXQogICAgICAgIF9DQUNIRS51cGRhdGUoa2VwdD1rZXB0LCBuYW1lcz1uYW1lcywgcmVqZWN0ZWQ9cmVqZWN0ZWQsIFBJTlY9UElOViwgU0dOPVNHTikKICAgIHJldHVybiBfQ0FDSEUKCgpkZWYgYWN0KGcsIHBoKToKICAgICIiIlRoZSBpbWFnZSBvZiBhIHBoYXNlIGZpZWxkIHVuZGVyIG9uZSBrZXB0IG1hcC4iIiIKICAgIHEgPSBucC5lbXB0eShOUyk7IHFbZ1snc2lnJ11dID0gZ1snZXBzJ10gKiBwaCArIGdbJ2NoaSddW2dbJ3NpZyddXTsgcmV0dXJuIHEKCgpkZWYgYmVzdF9nYXAocCwgcSk6CiAgICAiIiJTbWFsbGVzdCwgb3ZlciBldmVyeSBrZXB0IG1hcCwgb2YgdGhlIGxhcmdlc3QgZ2F1Z2UtaW52YXJpYW50IGJvbmQtYW5nbGUgZ2FwIGluIGRlZ3JlZXMKICAgIGJldHdlZW4gdGhlIGltYWdlIG9mIHAgYW5kIHE7IGFuZCB0aGUgaW5kZXggb2YgYSBtYXAgYXR0YWluaW5nIGl0LiIiIgogICAgbSA9IG1hcHMoKTsgdHAsIHRxID0gdGhldGEocCksIHRoZXRhKHEpCiAgICBnYXBzID0gbnAuZGVncmVlcyhucC5hYnMoRC53cmFwKG1bJ1NHTiddICogdHBbbVsnUElOViddXSAtIHRxKSkubWF4KGF4aXM9MSkpCiAgICBrID0gaW50KG5wLmFyZ21pbihnYXBzKSk7IHJldHVybiBmbG9hdChnYXBzW2tdKSwgawoKCmRlZiBzYW1lKHAsIHEpOgogICAgaWYgYWJzKEQuZW5lcmd5KHAsIEFQLCBXUCkgLSBELmVuZXJneShxLCBBUCwgV1ApKSA+PSBUT0xfRToKICAgICAgICByZXR1cm4gRmFsc2UKICAgIHJldHVybiBiZXN0X2dhcChwLCBxKVswXSA8IFRPTF9ERUcKCgpkZWYgcmVzdF9yZWFkaW5nKHBoKToKICAgICIiIlRoZSBSRVNUIHRlc3QgYW5kIHRoZSByZWFkaW5ncyBpdCBpcyBtYWRlIGZyb20uICBOb3RoaW5nIGlzIG1vdmVkLiIiIgogICAgZyA9IEQuZ3JhZChwaCwgQVAsIFdQKTsgZXYgPSBucC5saW5hbGcuZWlndmFsc2goRC5oZXNzKHBoLCBBUCwgV1ApKQogICAgciA9IGRpY3QoRT1ELmVuZXJneShwaCwgQVAsIFdQKSwgRTEyPSclLjEyZicgJSBELmVuZXJneShwaCwgQVAsIFdQKSwKICAgICAgICAgICAgIGdfb2ZmX3NpdGUwPWZsb2F0KG5wLmFicyhnWzE6XSkubWF4KCkpLCBnX3NpdGUwPWZsb2F0KGdbMF0pLAogICAgICAgICAgICAgaW5kZXg9aW50KChldiA8IC1UT0xfRVYpLnN1bSgpKSwgemVybz1pbnQoKG5wLmFicyhldikgPD0gVE9MX0VWKS5zdW0oKSksCiAgICAgICAgICAgICBsYW1iZGFfMT1mbG9hdChldltldiA+IFRPTF9FVl1bMF0pIGlmIChldiA+IFRPTF9FVikuYW55KCkgZWxzZSBOb25lKQogICAgclsncmVzdCddID0gYm9vbChyWydnX29mZl9zaXRlMCddIDwgVE9MX0cgYW5kIHJbJ2luZGV4J10gPT0gMCBhbmQgclsnemVybyddID09IDEpCiAgICByZXR1cm4gcgoKCmRlZiBpc19yZXN0KHBoKToKICAgIHJldHVybiByZXN0X3JlYWRpbmcocGgpWydyZXN0J10KCgpkZWYgY2xhc3NlcyhzdGF0ZXMpOgogICAgIiIiQ29ubmVjdGVkIGNvbXBvbmVudHMgb2YgU0FNRSBvdmVyIGEgbGlzdCBvZiBwaGFzZSBmaWVsZHMuICBSZXR1cm5zIGxpc3RzIG9mIGxpc3QgaW5kaWNlcy4iIiIKICAgIEUgPSBbRC5lbmVyZ3kocywgQVAsIFdQKSBmb3IgcyBpbiBzdGF0ZXNdOyBwYXIgPSBsaXN0KHJhbmdlKGxlbihzdGF0ZXMpKSkKICAgIGRlZiByb290KGspOgogICAgICAgIHdoaWxlIHBhcltrXSAhPSBrOgogICAgICAgICAgICBwYXJba10gPSBwYXJbcGFyW2tdXTsgayA9IHBhcltrXQogICAgICAgIHJldHVybiBrCiAgICBmb3IgYSBpbiByYW5nZShsZW4oc3RhdGVzKSk6CiAgICAgICAgZm9yIGIgaW4gcmFuZ2UoYSArIDEsIGxlbihzdGF0ZXMpKToKICAgICAgICAgICAgaWYgcm9vdChhKSA9PSByb290KGIpIG9yIGFicyhFW2FdIC0gRVtiXSkgPj0gVE9MX0U6CiAgICAgICAgICAgICAgICBjb250aW51ZQogICAgICAgICAgICBpZiBiZXN0X2dhcChzdGF0ZXNbYV0sIHN0YXRlc1tiXSlbMF0gPCBUT0xfREVHOgogICAgICAgICAgICAgICAgcGFyW3Jvb3QoYildID0gcm9vdChhKQogICAgb3V0ID0ge30KICAgIGZvciBrIGluIHJhbmdlKGxlbihzdGF0ZXMpKToKICAgICAgICBvdXQuc2V0ZGVmYXVsdChyb290KGspLCBbXSkuYXBwZW5kKGspCiAgICByZXR1cm4gbGlzdChvdXQudmFsdWVzKCkpCgoKaWYgX19uYW1lX18gPT0gJ19fbWFpbl9fJzoKICAgIGltcG9ydCBqc29uCiAgICBtID0gbWFwcygpOyBybmcgPSBucC5yYW5kb20uZGVmYXVsdF9ybmcoMjAyNjEwMDUpCiAgICBGID0gW3JuZy51bmlmb3JtKC1ucC5waSwgbnAucGksIE5TKSBmb3IgXyBpbiByYW5nZSg4KV0KICAgIHdFID0gd1QgPSAwLjAKICAgIGZvciBnIGluIG1bJ2tlcHQnXToKICAgICAgICBmb3IgZiBpbiBGOgogICAgICAgICAgICBxID0gYWN0KGcsIGYpCiAgICAgICAgICAgIHdFID0gbWF4KHdFLCBhYnMoRC5lbmVyZ3kocSwgQVAsIFdQKSAtIEQuZW5lcmd5KGYsIEFQLCBXUCkpKQogICAgICAgICAgICB0ZiA9IHRoZXRhKGYpOyB0aSA9IG5wLmVtcHR5KE5CKTsgdGlbZ1snYnAnXV0gPSBnWydvJ10gKiBnWydlcHMnXSAqIHRmCiAgICAgICAgICAgIHdUID0gbWF4KHdULCBmbG9hdChucC5hYnMoRC53cmFwKHRoZXRhKHEpIC0gdGkpKS5tYXgoKSkpCiAgICBwcmludChqc29uLmR1bXBzKHsnbWFwcyBrZXB0LCBvZiAxMTUyIHNpdGUgbWFwcyB4IDIgc2lnbnMnOiBsZW4obVsna2VwdCddKSwKICAgICAgICAgICAgICAgICAgICAgICdtYXBzIHJlamVjdGVkJzogbGVuKG1bJ3JlamVjdGVkJ10pLAogICAgICAgICAgICAgICAgICAgICAgJ2xhcmdlc3QgZ2F1Z2UtZml4IHJlc2lkdWFsIG92ZXIgMjg4IGJvbmRzLCByYWQnOiBtYXgoZ1sncmVzaWQnXSBmb3IgZyBpbiBtWydrZXB0J10pLAogICAgICAgICAgICAgICAgICAgICAgJ2xhcmdlc3QgfGRFfCBvdmVyIDggcmFuZG9tIGZpZWxkcywgcGFya2VkIHNldHRpbmcnOiB3RSwKICAgICAgICAgICAgICAgICAgICAgICdsYXJnZXN0IHx0aGV0YShpbWFnZSkgLSBzaWduZWQgcGVybXV0YXRpb258LCByYWQnOiB3VCwKICAgICAgICAgICAgICAgICAgICAgICdldmVyeSBrZXB0IG1hcCBleGFjdCB0byAxZS05IGluIEUnOiBib29sKHdFIDwgVE9MX0UpfSwgaW5kZW50PTEpKQo='

# Source file: run_parkedB2.py in C:\Users\Georg\Downloads\PARKED_B2_code.tar.gz
# Lines 155-171
# SHA-256 84308424d596abcfa2632900a01c548d9f8210d52d8d9d405a3a96fba297e39e
# Not executed. The relax that runs is the restore-cycle copy below.
RELAX_B64 = 'ZGVmIHJlbGF4KHBoLCBhbGxvd2VkX3dpbmQpOgogICAgIiIiT05FIGNyb3NzaW5nIGVxdWFsIHRvIGFsbG93ZWRfd2luZCBpcyBhY2NlcHRlZCB0aGUgZmlyc3QgdGltZSBpdCBpcyBvZmZlcmVkOyBldmVyeSBvdGhlcgogICAgY2hhbmdlIG9mIGNoaSBpcyByZWZ1c2VkLCBiZWZvcmUgYW5kIGFmdGVyLiAgV2hldGhlciBpdCBpcyB1c2VkIGlzIHJldHVybmVkLCBub3QgcmVxdWlyZWQuIiIiCiAgICBwaCA9IHBoLmNvcHkoKTsgYzAgPSBELmNoaShwaCwgQSk7IGFsID0gMC4wMjU7IGFjYyA9IHJlZiA9IDA7IHVzZWQgPSBGYWxzZQogICAgZm9yIF8gaW4gcmFuZ2UoNDAwMDAwMCk6CiAgICAgICAgZyA9IEQuZ3JhZChwaCwgQSwgVyk7IGdbMF0gPSAwLjAKICAgICAgICBpZiBucC5hYnMoZykubWF4KCkgPCAxZS05OiByZXR1cm4gcGgsIGFjYywgcmVmLCBUcnVlLCB1c2VkCiAgICAgICAgcSA9IHBoIC0gYWwgKiBnCiAgICAgICAgY3EgPSBELmNoaShxLCBBKQogICAgICAgIGlmIG5vdCBucC5hcnJheV9lcXVhbChjcSwgYzApOgogICAgICAgICAgICBpZiAobm90IHVzZWQpIGFuZCBucC5hcnJheV9lcXVhbChjcSAtIGMwLCBhbGxvd2VkX3dpbmQpOgogICAgICAgICAgICAgICAgdXNlZCA9IFRydWU7IGMwID0gY3E7IHBoID0gcTsgYWNjICs9IDE7IGFsID0gMC4wMjU7IGNvbnRpbnVlCiAgICAgICAgICAgIHJlZiArPSAxOyBhbCAqPSAwLjUKICAgICAgICAgICAgaWYgYWwgPCAxZS0xMjogcmV0dXJuIHBoLCBhY2MsIHJlZiwgRmFsc2UsIHVzZWQKICAgICAgICAgICAgY29udGludWUKICAgICAgICBwaCA9IHE7IGFjYyArPSAxOyBhbCA9IDAuMDI1CiAgICByZXR1cm4gcGgsIGFjYywgcmVmLCBGYWxzZSwgdXNlZAo='

HASH_CARD = '9e5985b2a29ec29647f2526ef1efa7e27f1bcb32ad77f4b54746d718c9888332'
HASH_SAME = '93a9dd0de5d640514dfcf995a9b695ade354a9d9a9c5024090e8f9fa06e83a2b'
HASH_B2 = '84308424d596abcfa2632900a01c548d9f8210d52d8d9d405a3a96fba297e39e'
HASH_RESTORE = 'c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62'
HASH_RESTORE_OUT = '387e9569e5b16a8434dcb94ea257d917c8a1d0a6bd323537c231ff4b8cb17919'
HASH_WIRE = '591231dac80bb75f16f03b50e39fd2c47781a981ff5c215e44e9165e1967c314'
HASH_GROUND = '5b03d267a392bb51473baf0cda52addd04d60c5efacd33cfbbc7bc1c991ee61e'
HASH_X0 = '2b5e386665bb5b919a2106df88a9c8342cdd769842677d04630cd092cdf76857'
HASH_P3 = '6f42680aaa64b3b33224d50b7dc4abaaf098801debbb54a360c5a2c73de3b54d'
BUF_GROUND = '0dabcfc2e97d4fd881328f5ced9b1a0a28d8dda93f893c63ddff5b1a2645039a'
BUF_X0 = '7c5c94bb5ef3a85daaf6d1dbf1556f4722847d69c9225c457be41957814b1025'
BUF_P3 = '624bf7e8565aa0cd65c47c3d7600e02601f472872b7afdcc21cc8f4bb6b4467c'

EXPECT = {
    'ground': (-203.646752981719, []),
    'X0': (-200.455783854094, [9, 10, 141, 142]),
    'S(X0)': (-200.455783854094, [8, 9, 140, 141]),
    'P3': (-199.673205267194, [8, 9, 10, 140, 141, 142]),
}
NAMED_SETS = {
    (): 'ground',
    (9, 10, 141, 142): 'X0',
    (8, 9, 140, 141): 'S(X0)',
    (8, 9, 10, 140, 141, 142): 'P3',
}
P3_SET = (8, 9, 10, 140, 141, 142)
SPLIT_SET = (8, 10, 140, 142)
MIDDLE_SET = (9, 141)
STAB_NAMES = (('e', 0, 0, 1), ('mx', 7, 0, -1), ('my', 0, 0, 1), ('r180', 7, 0, -1))
LOAD_E = {
    'P3': {
        'parked': -199.673205267194,
        'open': -198.505068924089,
        'closed': -198.493077466958,
    },
    'ground': {
        'parked': -203.646752981719,
        'open': -202.232539419346,
        'closed': -202.192851249390,
    },
}

D = None
THETA = None
ACT = None
WRAP = None
A0_REF = None
A0_SEEN = {'n': 0, 'bad': 0}
LOGF = None
STATE = {}


def sha(b):
    return hashlib.sha256(b).hexdigest()


def log(msg):
    LOGF.write(msg + '\n')
    LOGF.flush()


def pass_A0():
    # The array passed into chi, dset and the crossing raw.
    A0_SEEN['n'] += 1
    if A0_REF is not D.A0:
        A0_SEEN['bad'] += 1
    return A0_REF


def fmt_lam(x):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 259-260
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    return 'none' if x is None else '%.6e' % x


def rel_cells(chi, ref):
    return [i for i in range(len(chi)) if int(chi[i]) != int(ref[i])]


def fmt_set(cells):
    return '[' + ', '.join(str(int(x)) for x in cells) + ']'


def name_rel(cells, c_side):
    key = tuple(sorted(int(x) for x in cells))
    base = NAMED_SETS.get(key)
    if base is None:
        return 'other ' + fmt_set(key)
    if not c_side:
        return base
    if base == 'ground':
        return 'C(ground)'
    return 'C(' + base + ')'


def on_cut_deg(deg):
    return abs(abs(float(deg)) - 180.0) <= 1e-4


def _angle_gap(p, q):
    if isinstance(p, (int, float)) or isinstance(q, (int, float)):
        return 0.0 if p == q else 1.0
    tp = THETA(p)
    tq = THETA(q)
    return float(np.degrees(np.abs(WRAP(tp - tq))).max())


def angle_gap(p, q):
    return _angle_gap(p, q)


def gap_under(g, p, q):
    return angle_gap(ACT(g, p), q)


def lattice_shift(a, b):
    A = set(int(x) for x in a)
    B = set(int(x) for x in b)
    if len(A) != len(B) or len(A) == 0 or A == B:
        return False
    def pack(cells, dx, dy):
        out = set()
        for c in cells:
            x = (c % 12 + dx) % 12
            y = (c // 12 + dy) % 12
            out.add(x + 12 * y)
        return out
    for dx in range(12):
        for dy in range(12):
            if dx == 0 and dy == 0:
                continue
            if pack(A, dx, dy) == B:
                return True
    return False


def category_of(name, start, phases, target):
    if (not phases) or any((not r['converged']) or r.get('nudge_stop') or r.get('degenerate') for r in phases):
        return 'Unclassified'
    if len(phases) < 3 or phases[1]['phase'] != 'closed' or phases[2]['phase'] != 'parked':
        return 'Unclassified'
    if phases[1]['on_cut']:
        return 'On-cut'
    parked = phases[2]
    s0 = tuple(sorted(int(x) for x in start['rel']))
    sf = tuple(sorted(int(x) for x in parked['rel']))
    if sf == s0 and abs(parked['E'] - start['E']) < 1e-9 and angle_gap(parked['ph'], start['ph']) <= 1e-4:
        return 'No change'
    if name in ('X0', 'S(X0)', 'C(X0)', 'C(S(X0))') and target is not None:
        st = tuple(sorted(int(x) for x in target['rel']))
        if sf == st and abs(parked['E'] - target['E']) < 1e-9 and angle_gap(parked['ph'], target['ph']) <= 1e-4:
            return 'Restores'
    if lattice_shift(s0, sf):
        return 'Moves'
    if set(sf) < set(s0):
        return 'Erases'
    if name in ('ground', 'C(ground)') and len(sf) > 0:
        return 'Writes'
    return 'Other rest'


def read_state(D, ph, A, w, A0):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 262-280
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    # DECLARED CHANGE (a): chi and dset use A0. Energy, gradient and Hessian use A, w.
    g = D.grad(ph, A, w)
    ev = np.linalg.eigvalsh(D.hess(ph, A, w))
    tol = 1e-9
    index = int((ev < -tol).sum())
    zero = int((np.abs(ev) <= tol).sum())
    others = ev[np.abs(ev) > tol]
    lam = float(others[0]) if others.size else None
    return {
        'E': D.energy(ph, A, w),
        'chi': D.chi(ph, A0),
        'dset': D.dset(ph, A0),
        'g_off': float(np.abs(g[1:]).max()),
        'g_all': float(np.abs(g).max()),
        'g0': float(g[0]),
        'index': index,
        'zero': zero,
        'lam': lam,
    }


def same_chi(a, b):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 282-283
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    return np.array_equal(a['chi'], b['chi'])


def same_rest(a, b):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 285-286
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    return np.array_equal(a['chi'], b['chi']) and abs(a['E'] - b['E']) < 1e-9


def relax(D, ph, A, W, A0):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 288-329
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    # DECLARED CHANGE (a): D.chi and D.raw use A0. D.grad uses A, W.
    """run_parkedB2.py lines 155-171 with the site-0 freeze, the single allowed wind,
    the refusal of chi changes and the step-halving deleted. Chi changes are logged."""
    ph = ph.copy()
    c0 = D.chi(ph, A0)
    al = 0.025
    acc = 0
    events = []
    max_raw = 0.0
    max_dw = 0.0
    for _ in range(4000000):
        g = D.grad(ph, A, W)
        if np.abs(g).max() < 1e-9:
            return ph, acc, True, events, max_raw, max_dw
        raw0 = D.raw(ph, A0)
        w0 = D.wrap(raw0)
        q = ph - al * g
        raw1 = D.raw(q, A0)
        draw = np.abs(raw1 - raw0)
        step_raw = float(draw.max())
        if step_raw > max_raw:
            max_raw = step_raw
        w1 = D.wrap(raw1)
        dw = w1 - w0
        step_dw = float(np.abs(dw).max())
        if step_dw > max_dw:
            max_dw = step_dw
        cq = D.chi(q, A0)
        dchi = cq - c0
        if (not np.array_equal(cq, c0)) or step_dw > np.pi:
            bonds = np.nonzero(np.abs(dw) > np.pi)[0]
            events.append({
                'dchi': dchi.copy(),
                'bonds_pi': [(int(b), float(dw[b])) for b in bonds],
                'pre': ph.copy(),
                'post': q.copy(),
            })
            c0 = cq
        ph = q
        acc += 1
        al = 0.025
    return ph, acc, False, events, max_raw, max_dw


def label_step(D, bonds, dchi):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 331-345
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    if len(bonds) == 0:
        return [] if not np.any(dchi) else None
    if len(bonds) > 8:
        return None
    found = []
    for ks in itertools.product((+1, -1), repeat=len(bonds)):
        s = np.zeros(D.NF, dtype=int)
        for b, k in zip(bonds, ks):
            s += D.wind(b, k)
        if np.array_equal(s, dchi):
            found.append(list(zip(bonds, ks)))
    if len(found) == 1:
        return found[0]
    return None


def classify(D, events, max_raw):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 347-363
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    thr = 2 * np.pi - max_raw
    crossings = []
    chi_fail = False
    cut_ok = max_raw < np.pi
    for evn in events:
        bonds = [b for b, dw in evn['bonds_pi'] if abs(dw) >= thr]
        labels = label_step(D, bonds, evn['dchi']) if cut_ok else None
        if labels is None:
            chi_fail = True
            crossings.append({'fail': True, 'bonds': bonds, 'pre': evn['pre'], 'post': evn['post']})
        else:
            for b, k in labels:
                crossings.append({'fail': False, 'bond': int(b), 'k': int(k), 'pre': evn['pre'], 'post': evn['post']})
            if len(labels) == 0 and np.any(evn['dchi']):
                chi_fail = True
    return crossings, chi_fail, thr, cut_ok


def nudge_vector(D, ph, A, w):
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 365-374 are the site-0-deleted vector. They are not executed.
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    # DECLARED CHANGE (b): full Hessian, uniform direction projected out.
    H = D.hess(ph, A, w)
    u = np.ones(D.NS, dtype=float)
    u /= np.linalg.norm(u)
    P = np.eye(D.NS) - np.outer(u, u)
    Hp = P @ H @ P
    ev, V = np.linalg.eigh(Hp)
    align = np.abs(V.T @ u)
    k_u = int(np.argmax(align))
    keep = [i for i in range(D.NS) if i != k_u]
    ev_r = ev[keep]
    V_r = V[:, keep]
    ev0 = float(ev_r[0])
    ev1 = float(ev_r[1])
    gap = abs(ev0 - ev1)
    v = V_r[:, 0].copy()
    v = v - u * float(np.dot(u, v))
    nrm = float(np.linalg.norm(v))
    if gap <= 1e-9 or nrm == 0.0:
        return None, ev0, ev1, nrm, True
    v /= nrm
    return v, ev0, ev1, nrm, False


def setting_for(bond, phase):
    A = D.A0.copy()
    w = np.ones(D.NB)
    if phase in ('open', 'closed'):
        A[int(bond)] = D.A0[int(bond)] + np.pi
    if phase == 'open':
        w[int(bond)] = 0.0
    if phase not in ('open', 'closed', 'parked', 'settle'):
        raise ValueError(phase)
    return A, w


def blank_phase(phase, steps, ok, crossings, chi_fail, max_raw, max_dw, thr, cut_ok):
    return {
        'phase': phase,
        'steps': steps,
        'steps_base': steps,
        'steps_plus': None,
        'steps_minus': None,
        'crossings': crossings,
        'cross_base': crossings,
        'cross_plus': None,
        'cross_minus': None,
        'chi_fail': bool(chi_fail) or (not cut_ok),
        'max_raw': max_raw,
        'max_dw': max_dw,
        'thr': thr,
        'cut_ok': bool(cut_ok),
        'converged': bool(ok),
        'nudged': False,
        'nudge_stop': False,
        'degenerate': False,
        'nudge_ev0': None,
        'nudge_ev1': None,
        'ph_plus': None,
        'ph_minus': None,
        'E_plus': None,
        'E_minus': None,
        'rel_plus': None,
        'rel_minus': None,
    }


def annotate(crossings, ref_chi, c_side):
    if not crossings:
        return
    for c in crossings:
        if c.get('fail') or 'post' not in c:
            c['target'] = 'unlabelled'
            continue
        chi = D.chi(c['post'], pass_A0())
        c['target'] = name_rel(rel_cells(chi, ref_chi), c_side)


def finish_geom(rec, ph, bond, ref_chi, c_side):
    rec['ph'] = ph
    if ref_chi is None:
        ref_chi = rec['chi']
    rec['rel'] = rel_cells(rec['chi'], ref_chi)
    annotate(rec.get('crossings'), ref_chi, c_side)
    annotate(rec.get('cross_base'), ref_chi, c_side)
    annotate(rec.get('cross_plus'), ref_chi, c_side)
    annotate(rec.get('cross_minus'), ref_chi, c_side)
    if bond is None:
        rec['on_cut'] = False
        rec['faces'] = []
        rec['tilt_deg'] = None
        return
    ang = np.degrees(THETA(ph))
    rec['tilt_deg'] = float(ang[int(bond)])
    rec['on_cut'] = on_cut_deg(rec['tilt_deg'])
    faces = []
    for c in D.faces_of(int(bond)):
        bs = [int(b) for b in D.FACE[c]]
        faces.append([int(c), [[b, float(ang[b])] for b in bs]])
    rec['faces'] = faces


def run_phase(ph, A, w, bond, phase, ref_chi, c_side, tag):
    ph2, steps, ok, events, max_raw, max_dw = relax(D, ph, A, w, pass_A0())
    crossings, chi_fail, thr, cut_ok = classify(D, events, max_raw)
    rec = read_state(D, ph2, A, w, pass_A0())
    extra = blank_phase(phase, steps, ok, crossings, chi_fail, max_raw, max_dw, thr, cut_ok)
    rec.update(extra)
    rec['ph_saddle'] = ph2
    rec['E_saddle'] = rec['E']
    if not ok:
        rec['nudge_stop'] = False
        finish_geom(rec, ph2, bond, ref_chi, c_side)
        log('%s cap steps %d E %.12f' % (tag, steps, rec['E']))
        return rec, ph2, True
    if rec['index'] >= 1 or rec['zero'] >= 2:
        v, ev0, ev1, nrm, degenerate = nudge_vector(D, ph2, A, w)
        rec['nudge_ev0'] = ev0
        rec['nudge_ev1'] = ev1
        rec['nudged'] = not degenerate
        if degenerate:
            rec['degenerate'] = True
            rec['nudge_stop'] = True
            rec['nudged'] = False
            finish_geom(rec, ph2, bond, ref_chi, c_side)
            log('%s eigenvalue gap %.3e and %.3e nudge not applied' % (tag, ev0, ev1))
            return rec, ph2, True
        lands = {}
        for sign in (+1.0, -1.0):
            phn, sn, okn, evn, mr, md = relax(D, ph2 + sign * 0.05 * v, A, w, pass_A0())
            cr, cf, thrn, cutn = classify(D, evn, mr)
            rn = read_state(D, phn, A, w, pass_A0())
            rn.update(blank_phase(phase, sn, okn, cr, cf, mr, md, thrn, cutn))
            rn['ph_saddle'] = phn
            finish_geom(rn, phn, bond, ref_chi, c_side)
            lands[sign] = rn
            log('%s nudge sign %+.2f steps %d conv %d E %.12f set %s idx %d' % (
                tag, sign, sn, int(okn), rn['E'], fmt_set(rn['rel']), rn['index']))
        lp = lands[+1.0]
        lm = lands[-1.0]
        rec['steps_plus'] = lp['steps']
        rec['steps_minus'] = lm['steps']
        rec['cross_plus'] = lp['crossings']
        rec['cross_minus'] = lm['crossings']
        rec['ph_plus'] = lp['ph']
        rec['ph_minus'] = lm['ph']
        rec['E_plus'] = lp['E']
        rec['E_minus'] = lm['E']
        rec['rel_plus'] = lp['rel']
        rec['rel_minus'] = lm['rel']
        rec['tilt_plus'] = lp.get('tilt_deg')
        rec['tilt_minus'] = lm.get('tilt_deg')
        rec['on_cut_plus'] = lp.get('on_cut')
        rec['on_cut_minus'] = lm.get('on_cut')
        rec['chi_fail'] = rec['chi_fail'] or lp['chi_fail'] or lm['chi_fail']
        rec['cut_ok'] = rec['cut_ok'] and lp['cut_ok'] and lm['cut_ok']
        rec['max_raw'] = max(rec['max_raw'], lp['max_raw'], lm['max_raw'])
        both_rest = all(
            r['converged'] and r['index'] == 0 and r['zero'] == 1 and r['g_all'] < 1e-9
            for r in (lp, lm))
        same = both_rest and same_rest(lp, lm) and angle_gap(lp['ph'], lm['ph']) <= 1e-4
        if same:
            rec['E'] = lp['E']
            rec['chi'] = lp['chi']
            rec['dset'] = lp['dset']
            rec['g_off'] = lp['g_off']
            rec['g_all'] = lp['g_all']
            rec['g0'] = lp['g0']
            rec['index'] = lp['index']
            rec['zero'] = lp['zero']
            rec['lam'] = lp['lam']
            rec['converged'] = True
            rec['nudge_stop'] = False
            rec['crossings'] = list(rec['cross_base']) + list(lp['crossings'])
            rec['steps'] = rec['steps_base'] + lp['steps']
            finish_geom(rec, lp['ph'], bond, ref_chi, c_side)
            log('%s continued steps %d E %.12f set %s' % (tag, rec['steps'], rec['E'], fmt_set(rec['rel'])))
            return rec, lp['ph'], False
        rec['nudge_stop'] = True
        finish_geom(rec, ph2, bond, ref_chi, c_side)
        log('%s nudge stop' % tag)
        return rec, ph2, True
    finish_geom(rec, ph2, bond, ref_chi, c_side)
    log('%s steps %d E %.12f set %s idx %d zero %d raw %.3e' % (
        tag, rec['steps'], rec['E'], fmt_set(rec['rel']), rec['index'], rec['zero'], rec['max_raw']))
    return rec, ph2, False


def groups_of(crossings):
    if not crossings:
        return []
    order = []
    buckets = {}
    for i, c in enumerate(crossings):
        if 'pre' in c and 'post' in c:
            key = (id(c['pre']), id(c['post']))
        else:
            key = ('solo', i)
        if key not in buckets:
            buckets[key] = []
            order.append(key)
        buckets[key].append(c)
    return [buckets[k] for k in order]


def image_group(gmap, group):
    if any(c.get('fail') or 'bond' not in c for c in group):
        return None
    pre = ACT(gmap, group[0]['pre'])
    post = ACT(gmap, group[0]['post'])
    dchi = D.chi(post, pass_A0()) - D.chi(pre, pass_A0())
    bonds = [int(gmap['bp'][c['bond']]) for c in group]
    if len(set(bonds)) != len(bonds):
        return None
    found = label_step(D, bonds, dchi)
    if found is None:
        return None
    return tuple(sorted((int(b), int(k)) for b, k in found))


def group_sigs(crossings):
    out = []
    for group in groups_of(crossings):
        if any(c.get('fail') or 'bond' not in c for c in group):
            return None
        out.append(tuple(sorted((int(c['bond']), int(c['k'])) for c in group)))
    return tuple(out)


def image_sigs(gmap, crossings):
    out = []
    for group in groups_of(crossings):
        sig = image_group(gmap, group)
        if sig is None:
            return None
        out.append(sig)
    return tuple(out)


def rest_under(gmap, p, Ep, q, Eq):
    if p is None or q is None:
        return False
    if abs(Ep - Eq) >= 1e-9:
        return False
    return gap_under(gmap, p, q) <= 1e-4


def cross_equal(gmap, left, right):
    a = image_sigs(gmap, left or [])
    b = group_sigs(right or [])
    if a is None or b is None:
        return False
    return a == b


def letter2_c_phase(gmap, orig, img):
    notes = []
    if orig['steps_base'] != img['steps_base']:
        notes.append('base steps %s %s' % (orig['steps_base'], img['steps_base']))
    if bool(orig['nudged']) != bool(img['nudged']) or bool(orig['nudge_stop']) != bool(img['nudge_stop']):
        notes.append('nudge flags differ')
    if bool(orig.get('degenerate')) != bool(img.get('degenerate')):
        notes.append('gap flags differ')
    if not rest_under(gmap, orig['ph_saddle'], orig['E_saddle'], img['ph_saddle'], img['E_saddle']):
        notes.append('saddle')
    if not cross_equal(gmap, orig['cross_base'], img['cross_base']):
        notes.append('base crossings')
    if sorted(orig['rel']) != sorted(img['rel']) and not orig['nudge_stop']:
        notes.append('set %s %s' % (fmt_set(orig['rel']), fmt_set(img['rel'])))
    if orig['nudged']:
        if orig['steps_plus'] != img['steps_minus'] or orig['steps_minus'] != img['steps_plus']:
            notes.append('paired steps %s %s vs %s %s' % (
                orig['steps_plus'], orig['steps_minus'], img['steps_plus'], img['steps_minus']))
        if not rest_under(gmap, orig['ph_minus'], orig['E_minus'], img['ph_plus'], img['E_plus']):
            notes.append('plus image')
        if not rest_under(gmap, orig['ph_plus'], orig['E_plus'], img['ph_minus'], img['E_minus']):
            notes.append('minus image')
        if not cross_equal(gmap, orig['cross_minus'], img['cross_plus']):
            notes.append('plus crossings')
        if not cross_equal(gmap, orig['cross_plus'], img['cross_minus']):
            notes.append('minus crossings')
    elif not orig['nudge_stop']:
        if orig['steps'] != img['steps']:
            notes.append('steps %s %s' % (orig['steps'], img['steps']))
        if not rest_under(gmap, orig['ph'], orig['E'], img['ph'], img['E']):
            notes.append('end')
    return notes


def q_land_ok(gmap, a, b):
    return rest_under(gmap, a[0], a[1], b[0], b[1]) and cross_equal(gmap, a[2], b[2])


def letter2_q_phase(gmap, left, right):
    notes = []
    if bool(left['nudged']) != bool(right['nudged']) or bool(left['nudge_stop']) != bool(right['nudge_stop']):
        notes.append('nudge flags differ')
    if bool(left.get('degenerate')) != bool(right.get('degenerate')):
        notes.append('gap flags differ')
    if not rest_under(gmap, left['ph_saddle'], left['E_saddle'], right['ph_saddle'], right['E_saddle']):
        notes.append('saddle')
    if not cross_equal(gmap, left['cross_base'], right['cross_base']):
        notes.append('base crossings')
    if left['nudged']:
        direct = (
            q_land_ok(gmap, (left['ph_plus'], left['E_plus'], left['cross_plus']),
                      (right['ph_plus'], right['E_plus'], right['cross_plus']))
            and q_land_ok(gmap, (left['ph_minus'], left['E_minus'], left['cross_minus']),
                          (right['ph_minus'], right['E_minus'], right['cross_minus']))
        )
        swap = (
            q_land_ok(gmap, (left['ph_plus'], left['E_plus'], left['cross_plus']),
                      (right['ph_minus'], right['E_minus'], right['cross_minus']))
            and q_land_ok(gmap, (left['ph_minus'], left['E_minus'], left['cross_minus']),
                          (right['ph_plus'], right['E_plus'], right['cross_plus']))
        )
        if not (direct or swap):
            notes.append('nudge pair')
    elif not left['nudge_stop']:
        if not rest_under(gmap, left['ph'], left['E'], right['ph'], right['E']):
            notes.append('end')
    return notes


def compare_runs(gmap, left, right, kind):
    notes = []
    if left['category'] != right['category']:
        notes.append('category %s %s' % (left['category'], right['category']))
    if len(left['phases']) != len(right['phases']):
        notes.append('phase count %d %d' % (len(left['phases']), len(right['phases'])))
    n = min(len(left['phases']), len(right['phases']))
    for i in range(n):
        if kind == 'C':
            got = letter2_c_phase(gmap, left['phases'][i], right['phases'][i])
        else:
            got = letter2_q_phase(gmap, left['phases'][i], right['phases'][i])
        for gnote in got:
            notes.append('%s %s' % (left['phases'][i]['phase'], gnote))
    return notes


def score_letter1(runs):
    notes = []
    ok = True
    for name, by_bond in runs.items():
        for bond, run in by_bond.items():
            for rec in run['phases']:
                if rec['chi_fail'] or (not rec['cut_ok']):
                    ok = False
                    notes.append('%s bond %s %s chi_fail %s cut_ok %s max_raw %.3e' % (
                        name, bond, rec['phase'], rec['chi_fail'], rec['cut_ok'], rec['max_raw']))
    return ok, notes



def map_label(nm):
    kind, tx, ty, eps = nm
    return '(%s, %d, %d, %+d)' % (kind, tx, ty, eps)


def stamp_sym(rec, maps4):
    # DECLARED CHANGE (d): one map's gap. SAME.py best_gap without the minimum over maps.
    if rec.get('ph') is None:
        rec['sym'] = []
        return
    rec['sym'] = [(map_label(nm), gap_under(g, rec['ph'], rec['ph'])) for nm, g in maps4]


def category_middle(phases, start, maps4):
    # DECLARED CHANGE (e): middle18 categories. An empty chi set is Erases to ground.
    if (not phases) or any((not r['converged']) or r.get('nudge_stop') or r.get('degenerate') for r in phases):
        return 'Unclassified', None
    if len(phases) < 3 or phases[0]['phase'] != 'open' or phases[1]['phase'] != 'closed' or phases[2]['phase'] != 'parked':
        return 'Unclassified', None
    if phases[0]['on_cut'] or phases[1]['on_cut']:
        return 'On-cut', None
    nudged = any(r.get('nudged') for r in phases)
    parked = phases[2]
    sym = parked.get('sym') or []
    broken = any(g > 1e-4 for _, g in sym)
    first = None
    for r in phases:
        if any(g > 1e-6 for _, g in (r.get('sym') or [])):
            first = r['phase']
            break
    if (not nudged) and broken:
        return 'Symmetry broken', first
    sf = tuple(sorted(int(x) for x in parked['rel']))
    if sf == P3_SET and abs(parked['E'] - start['E']) < 1e-9 and angle_gap(parked['ph'], start['ph']) <= 1e-4:
        return 'Keeps', None
    if sf == ():
        return 'Erases to ground', None
    if sf == SPLIT_SET:
        return 'Split pair', None
    if sf == MIDDLE_SET:
        return 'Middle only', None
    return 'Other rest', None


def control_notes(run):
    # The control must reproduce the pi-tilt row. category_of supplies the name Erases.
    notes = []
    if run.get('category') != 'Erases':
        notes.append('category %s' % run.get('category'))
    phases = run.get('phases') or []
    if len(phases) != 3:
        notes.append('phase count %d' % len(phases))
        return notes
    op, cl, pk = phases
    if op['steps'] != 3408:
        notes.append('open steps %d' % op['steps'])
    if cl['steps'] != 0:
        notes.append('closed steps %d' % cl['steps'])
    if pk['steps'] != 20278:
        notes.append('parked steps %d' % pk['steps'])
    if ('%.12f' % pk['E']) != '-200.455783854094':
        notes.append('E %.12f' % pk['E'])
    if list(pk['rel']) != [9, 10, 141, 142]:
        notes.append('set %s' % fmt_set(pk['rel']))
    if ('%+.6f' % op['tilt_deg']) != '+170.042663':
        notes.append('open angle %+.6f' % op['tilt_deg'])
    if ('%+.6f' % pk['tilt_deg']) != '+78.681835':
        notes.append('parked angle %+.6f' % pk['tilt_deg'])

    def crosses(rec):
        return [(c.get('bond'), c.get('k'), c.get('target')) for c in rec['crossings']]

    if crosses(op) != [(16, -1, 'X0')]:
        notes.append('open crossings %s' % (crosses(op),))
    if crosses(cl) != []:
        notes.append('closed crossings %s' % (crosses(cl),))
    if crosses(pk) != []:
        notes.append('parked crossings %s' % (crosses(pk),))
    if op.get('chi_fail') or cl.get('chi_fail') or pk.get('chi_fail'):
        notes.append('chi_fail')
    return notes


def closure_notes(rec, maps4, bond):
    notes = []
    if rec.get('ph_plus') is None or rec.get('ph_minus') is None:
        return notes
    A, w = setting_for(bond, rec['phase'])
    lands = ((rec['ph_plus'], rec['E_plus']), (rec['ph_minus'], rec['E_minus']))
    for nm, g in maps4:
        for p, _e in lands:
            im = ACT(g, p)
            e_im = D.energy(im, A, w)
            hit = False
            for q, eq in lands:
                if abs(e_im - eq) < 1e-9 and angle_gap(im, q) <= 1e-4:
                    hit = True
            if not hit:
                notes.append('%s %s' % (rec['phase'], map_label(nm)))
                break
    return notes


def run_bond(ph0, bond, ref, c_side, name, maps4):
    ph = ph0
    phases = []
    for phase in ('open', 'closed', 'parked'):
        A, w = setting_for(bond, phase)
        tag = '%s bond %d %s' % (name, bond, phase)
        rec, ph, stop = run_phase(ph, A, w, bond, phase, ref, c_side, tag)
        stamp_sym(rec, maps4)
        if rec.get('nudged') or rec.get('nudge_stop'):
            rec['closure'] = closure_notes(rec, maps4, bond)
        phases.append(rec)
        if stop or (not rec['converged']):
            break
    return phases


def setting_notes(ph, maps4):
    notes = []
    for nm, g in maps4:
        gap = gap_under(g, ph, ph)
        if gap > 1e-4:
            notes.append('angles %s %.3e' % (map_label(nm), gap))
        if int(g['bp'][18]) != 18 or float((g['o'] * g['eps'])[18]) <= 0.0:
            notes.append('bond 18 %s' % map_label(nm))
        im = ACT(g, ph)
        for phase in ('open', 'closed', 'parked'):
            A, w = setting_for(18, phase)
            e1 = D.energy(ph, A, w)
            e2 = D.energy(im, A, w)
            if abs(e1 - e2) >= 1e-9:
                notes.append('energy %s %s %.3e' % (map_label(nm), phase, e1 - e2))
    return notes


def score_letter3(run):
    cat = run['category']
    if cat in ('On-cut', 'Unclassified', 'Symmetry broken'):
        rows = [('open', cat, 'excluded'), ('final', cat, 'excluded')]
        return True, rows, 0, 0, 2
    rows = []
    hits = 0
    misses = 0
    open_rel = []
    if run['phases'] and run['phases'][0]['phase'] == 'open':
        open_rel = list(run['phases'][0]['rel'])
    open_ok = tuple(open_rel) == P3_SET
    rows.append(('open', fmt_set(open_rel), 'hit' if open_ok else 'miss'))
    hits += int(open_ok)
    misses += int(not open_ok)
    final_ok = cat == 'Keeps'
    rows.append(('final', cat, 'hit' if final_ok else 'miss'))
    hits += int(final_ok)
    misses += int(not final_ok)
    return misses == 0, rows, hits, misses, 0


def fmt_cross(crossings):
    if not crossings:
        return 'none'
    bits = []
    for c in crossings:
        if c.get('fail') or 'bond' not in c:
            bits.append('unlabelled')
        else:
            bits.append('bond %d label %+d target %s' % (c['bond'], c['k'], c.get('target', 'unnamed')))
    return '; '.join(bits)


def fmt_faces(rec):
    lines = []
    for face in rec.get('faces') or []:
        c, pairs = face
        bits = ', '.join('%d %+.6f deg' % (b, a) for b, a in pairs)
        lines.append('face %d: %s' % (c, bits))
    return lines


def banned_hits(text):
    low = text.lower()
    hits = []
    for w in ('barrier', 'lifetime', 'arrhenius', 'temperature', 'survival', 'readout'):
        if w in low:
            hits.append(w)
    for w in ('rate', 'task', 'fit'):
        if re.search(r'\b' + w + r'\b', low):
            hits.append(w)
    return hits


def render():
    L = []
    w = L.append
    w('# OUTCOME — pi read at the middle bond')
    w('')
    w('Prediction `%s`.' % PRED_HASH)
    w('Script `%s`.' % STATE.get('script_hash', ''))
    w('Python %s. NumPy %s.' % (STATE.get('py', ''), STATE.get('npy', '')))
    w('Seconds %.1f.' % STATE.get('seconds', 0.0))
    w('')
    w('## Letter 0')
    w('')
    w('Letter 0 %s.' % ('HOLD' if STATE.get('letter0') else 'MISS'))
    for row in STATE.get('checks', []):
        w('- %s: %s' % (row[0], 'HOLD' if row[1] else 'MISS'))
    w('')
    wind = STATE.get('wind', {})
    for b in (16, 18, 20):
        if b in wind:
            w('- wind(%d, 1) cells %s' % (b, fmt_set(wind[b])))
    for label, src, dest, sgn, cells in STATE.get('carries', []):
        w('- %s carries bond %d to bond %d, sign %+.0f, cells %s' % (label, src, dest, sgn, fmt_set(cells)))
    a0n = STATE.get('a0_n', A0_SEEN['n'])
    a0b = STATE.get('a0_bad', A0_SEEN['bad'])
    w('- A passed to chi, dset and crossing detection equals A0: %s (calls %d, bad %d)' % (
        'HOLD' if a0b == 0 and a0n > 0 else 'MISS', a0n, a0b))
    w('')
    w('Settled parked readings:')
    w('')
    for name, rec in STATE.get('settled_order', []):
        w('- %s E %.12f set %s index %d zero %d lam %s max|g| %.6e steps %d' % (
            name, rec['E'], fmt_set(rec['rel']), rec['index'], rec['zero'],
            fmt_lam(rec['lam']), rec['g_all'], rec['steps']))
    ctrl = STATE.get('control')
    if ctrl is not None:
        w('')
        w('Control, P3 under bond 16:')
        w('')
        w('- category: %s' % ctrl['category'])
        for note in ctrl.get('notes', []):
            w('- difference: %s' % note)
        for rec in ctrl['phases']:
            w('- %s steps %d E %.12f set %s angle %s' % (
                rec['phase'], rec['steps'], rec['E'], fmt_set(rec.get('rel') or []),
                'none' if rec.get('tilt_deg') is None else '%+.6f' % rec['tilt_deg']))
            w('  - crossings: %s' % fmt_cross(rec['crossings']))
    w('')
    w('## Letter 1')
    w('')
    if not STATE.get('letter1_ran'):
        w('Letter 1 not run.')
    else:
        w('Letter 1 %s.' % ('HOLD' if STATE.get('letter1') else 'MISS'))
        for note in STATE.get('letter1_notes', []):
            w('- %s' % note)
        w('')
        for name, bond, run in STATE.get('run_order', []):
            w('### %s bond %d' % (name, bond))
            w('')
            w('- category: %s' % run['category'])
            if run.get('sym_first'):
                w('- first phase over 1e-6 deg: %s' % run['sym_first'])
            parked = None
            for rec in run['phases']:
                if rec['phase'] == 'parked' and not rec.get('nudge_stop') and rec.get('converged'):
                    parked = rec
            if parked is not None and run['category'] not in ('Unclassified', 'On-cut'):
                w('- final E: %.12f' % parked['E'])
                w('- chi set: %s' % fmt_set(parked['rel']))
                w('- lowest nonzero eigenvalue: %s' % fmt_lam(parked['lam']))
            elif run['phases']:
                last = run['phases'][-1]
                w('- final parked rest: not reached')
                w('- last phase %s E: %.12f' % (last['phase'], last['E']))
                w('- last chi set: %s' % fmt_set(last.get('rel') or []))
                w('- lowest nonzero eigenvalue: %s' % fmt_lam(last.get('lam')))
                if last.get('E_plus') is not None:
                    w('- plus E: %.12f set %s' % (last['E_plus'], fmt_set(last['rel_plus'])))
                    w('- minus E: %.12f set %s' % (last['E_minus'], fmt_set(last['rel_minus'])))
            steps_bits = []
            total = 0
            for rec in run['phases']:
                steps_bits.append('%s %d' % (rec['phase'], rec['steps']))
                total += rec['steps']
            w('- step count: %s (sum %d)' % (', '.join(steps_bits), total))
            open_flag = 'not run'
            closed_flag = 'not run'
            open_rec = None
            for rec in run['phases']:
                if rec['phase'] == 'open':
                    open_flag = 'yes' if rec['on_cut'] else 'no'
                    open_rec = rec
                if rec['phase'] == 'closed':
                    closed_flag = 'yes' if rec['on_cut'] else 'no'
            w('- on cut: open %s, closed %s' % (open_flag, closed_flag))
            if open_rec is not None and open_rec.get('tilt_deg') is not None:
                ang = open_rec['tilt_deg']
                if open_rec['on_cut']:
                    side = 'on cut'
                elif ang > 0.0:
                    side = 'positive'
                else:
                    side = 'negative'
                w('- open landing set: %s' % fmt_set(open_rec['rel']))
                w('- open bond angle: %+.6f deg, side %s' % (ang, side))
            w('- crossings:')
            for rec in run['phases']:
                w('  - %s: %s' % (rec['phase'], fmt_cross(rec['crossings'])))
                if rec.get('nudged') or rec.get('nudge_stop'):
                    w('  - %s base: %s' % (rec['phase'], fmt_cross(rec['cross_base'])))
                    w('  - %s plus: %s' % (rec['phase'], fmt_cross(rec['cross_plus'])))
                    w('  - %s minus: %s' % (rec['phase'], fmt_cross(rec['cross_minus'])))
                    w('  - %s nudge eigenvalues: %s, %s' % (
                        rec['phase'], fmt_lam(rec.get('nudge_ev0')), fmt_lam(rec.get('nudge_ev1'))))
                    if rec.get('steps_plus') is not None:
                        w('  - %s nudge steps: plus %d, minus %d' % (
                            rec['phase'], rec['steps_plus'], rec['steps_minus']))
                    if rec.get('closure') is not None:
                        w('  - %s nudge closure: %s' % (
                            rec['phase'], 'closed' if not rec['closure'] else 'not closed ' + ', '.join(rec['closure'])))
            w('- A0 face angles:')
            for rec in run['phases']:
                for line in fmt_faces(rec):
                    w('  - %s %s' % (rec['phase'], line))
            w('- symmetry residual, deg:')
            for rec in run['phases']:
                bits = ', '.join('%s %.3e' % pair for pair in rec.get('sym') or [])
                w('  - %s: %s' % (rec['phase'], bits or 'none'))
            w('')
    w('## Letter 2')
    w('')
    if not STATE.get('letter2_ran'):
        w('Letter 2 not run.')
    else:
        w('Letter 2 %s.' % ('HOLD' if STATE.get('letter2') else 'MISS'))
        for row in STATE.get('pairs', []):
            w('- %s: %s' % (row['title'], 'HOLD' if row['ok'] else 'MISS'))
            w('  - steps: %s' % row['steps'])
            for note in row['notes']:
                w('  - %s' % note)
        w('')
    w('## Letter 3')
    w('')
    if not STATE.get('letter3_ran'):
        w('Letter 3 not run.')
    else:
        w('Letter 3 %s.' % ('HOLD' if STATE.get('letter3') else 'MISS'))
        w('')
        w('Hits %d. Misses %d. Excluded %d.' % (
            STATE.get('hits', 0), STATE.get('misses', 0), STATE.get('excluded', 0)))
        for kind, val, mark in STATE.get('rows', []):
            w('- %s: %s, %s' % (kind, val, mark))
    w('')
    w('## Verdict')
    w('')
    if STATE.get('letter0') and STATE.get('letter1') and STATE.get('letter2') and STATE.get('letter3'):
        w('Letters 0 to 3 hold.')
    else:
        w('The file does not hold.')
    text = '\n'.join(L) + '\n'
    return text


def write_outcome(text):
    hits = banned_hits(text)
    if hits:
        log('word check failed count %d' % len(hits))
        text = 'The outcome text failed its word check. Figures are in the lab log.\n'
    if not text.endswith('\n'):
        text += '\n'
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)


def pair_steps(first, second, kind):
    bits = []
    n = min(len(first['phases']), len(second['phases']))
    for i in range(n):
        a = first['phases'][i]
        b = second['phases'][i]
        if kind == 'C':
            bits.append(
                '%s base C %s original %s; C plus %s original minus %s; C minus %s original plus %s' % (
                    a['phase'], a['steps_base'], b['steps_base'],
                    a['steps_plus'], b['steps_minus'], a['steps_minus'], b['steps_plus']))
        else:
            bits.append(
                '%s bond16 base %s plus %s minus %s; bond20 base %s plus %s minus %s' % (
                    a['phase'], a['steps_base'], a['steps_plus'], a['steps_minus'],
                    b['steps_base'], b['steps_plus'], b['steps_minus']))
    return '; '.join(bits)


def settle_one(ph, name, ref_chi):
    A, w = setting_for(16, 'settle')
    c_side = name.startswith('C(')
    rec, ph2, stop = run_phase(ph, A, w, None, 'settle', ref_chi, c_side, 'settle ' + name)
    return rec, ph2


def main():
    global D, THETA, ACT, WRAP, A0_REF, LOGF
    t0 = time.time()
    STATE['t0'] = t0
    LOGF = open(LOG, 'w', encoding='utf-8', newline='\n', buffering=1)
    if os.path.exists(PHASES):
        os.remove(PHASES)
    here = open(os.path.abspath(__file__), 'rb').read()
    script_hash = sha(here)
    STATE['script_hash'] = script_hash
    STATE['py'] = sys.version.split()[0]
    STATE['npy'] = np.__version__
    print('HASH ' + script_hash, flush=True)
    log('HASH ' + script_hash)
    log('python ' + STATE['py'])
    log('numpy ' + STATE['npy'])
    checks = []

    def check(name, ok):
        checks.append((name, bool(ok)))
        log('check %s %s' % (name, 'HOLD' if ok else 'MISS'))
        return bool(ok)

    pred = open(PRED, 'rb').read()
    seal = open(SEAL, 'rb').read()
    check('prediction hash', sha(pred) == PRED_HASH and b'\r' not in pred)
    check('seal', seal == (PRED_HASH + '\n').encode('ascii') and b'\r' not in seal)
    card_src = base64.b64decode(CARD_B64)
    same_src = base64.b64decode(SAME_B64)
    relax_src = base64.b64decode(RELAX_B64)
    check('card bytes', sha(card_src) == HASH_CARD)
    check('SAME bytes', sha(same_src) == HASH_SAME)
    paths = {
        'drawing_card_v2.py': os.path.join(DL, 'drawing_card_v2.py'),
        'SAME.py': os.path.join(DL, 'SAME.py'),
        'WIRE_SYM.out': os.path.join(DL, 'WIRE_SYM.out'),
        'GROUND_chiralA_H05.npy': os.path.join(DL, 'GROUND_chiralA_H05.npy'),
        'PARKED_2x2.npy': os.path.join(DL, 'PARKED_2x2.npy'),
        'PARKED_3x2_t060.npy': os.path.join(DL, 'PARKED_3x2_t060.npy'),
        'restore_cycle.py': RESTORE_PY,
        'OUTCOME_restore_cycle.md': RESTORE_OUT,
    }
    file_hash = {}
    for name, path in paths.items():
        file_hash[name] = sha(open(path, 'rb').read())
        log('file %s %s' % (name, file_hash[name]))
    check('card file', file_hash['drawing_card_v2.py'] == HASH_CARD == sha(card_src))
    check('SAME file', file_hash['SAME.py'] == HASH_SAME == sha(same_src))
    check('restore script', file_hash['restore_cycle.py'] == HASH_RESTORE)
    check('restore outcome', file_hash['OUTCOME_restore_cycle.md'] == HASH_RESTORE_OUT)
    check('WIRE_SYM.out', file_hash['WIRE_SYM.out'] == HASH_WIRE)
    check('ground file', file_hash['GROUND_chiralA_H05.npy'] == HASH_GROUND)
    check('X0 file', file_hash['PARKED_2x2.npy'] == HASH_X0)
    check('P3 file', file_hash['PARKED_3x2_t060.npy'] == HASH_P3)
    tar_path = os.path.join(DL, 'PARKED_B2_code.tar.gz')
    with tarfile.open(tar_path, 'r:gz') as tf:
        raw_b2 = tf.extractfile('run_parkedB2.py').read()
    check('run_parkedB2.py', sha(raw_b2) == HASH_B2)
    b2_lines = raw_b2.decode('utf-8').splitlines()
    relax_disk = ('\n'.join(b2_lines[154:171]) + '\n').encode('utf-8')
    check('run_parkedB2.py lines 155-171', relax_disk == relax_src)
    check('pi-tilt prediction', sha(open(PI_PRED, 'rb').read()) == HASH_PI_PRED)
    check('pi-tilt script', sha(open(PI_SCRIPT, 'rb').read()) == HASH_PI_SCRIPT)
    check('pi-tilt outcome', sha(open(PI_OUT, 'rb').read()) == HASH_PI_OUT)
    STATE['checks'] = checks
    if not all(ok for _, ok in checks):
        STATE['letter0'] = False
        STATE['seconds'] = time.time() - t0
        write_outcome(render())
        print('LETTER0 MISS', flush=True)
        print('FAILED', flush=True)
        return
    mod = types.ModuleType('drawing_card_v2')
    mod.__file__ = '<copied drawing_card_v2.py>'
    mod.__name__ = 'drawing_card_v2'
    sys.modules['drawing_card_v2'] = mod
    exec(compile(card_src, '<copied drawing_card_v2.py>', 'exec'), mod.__dict__)
    same_ns = {'__name__': 'SAME', '__file__': '<copied SAME.py>'}
    exec(compile(same_src, '<copied SAME.py>', 'exec'), same_ns)
    D = mod
    THETA = same_ns['theta']
    ACT = same_ns['act']
    WRAP = D.wrap
    A0_REF = D.A0
    D.chiA(paths['GROUND_chiralA_H05.npy'])
    res = D.selftest(DL)
    npass = sum(1 for _, r in res if r == 'PASS')
    nfail = sum(1 for _, r in res if r == 'FAIL')
    nskip = sum(1 for _, r in res if r == 'SKIP')
    log('self-test %d PASS, %d FAIL, %d SKIPPED' % (npass, nfail, nskip))
    for n, r in res:
        if r != 'PASS':
            log('self-test %s %s' % (r, n))
    m = same_ns['maps']()
    log('maps kept %d rejected %d' % (len(m['kept']), len(m['rejected'])))
    names = m['names']
    kept = m['kept']
    s_hits = [i for i, nm in enumerate(names) if nm == ('e', 11, 0, -1)]
    c_hits = [i for i, nm in enumerate(names) if nm == ('e', 0, 0, -1)]
    # Source file: C:\Users\Georg\wren-local\restore_cycle.py
    # Lines 115-125
    # SHA-256 c6a7b4a3be30d86525e2f775524059e3714134144e22f588206c7f5998661d62
    q_hits = []
    for i, g in enumerate(kept):
        if int(g['sig'][0]) != 7:
            continue
        if int(g['bp'][16]) != 20 or int(g['bp'][18]) != 18 or int(g['bp'][20]) != 16:
            continue
        if int(g['bp'][21]) != 19 or int(g['bp'][285]) != 283:
            continue
        sgn = g['o'] * g['eps']
        if sgn[16] > 0 and sgn[18] > 0 and sgn[20] > 0 and sgn[21] < 0:
            q_hits.append(i)
    log('Q hits %d %s' % (len(q_hits), [names[i] for i in q_hits]))
    log('S hits %d C hits %d' % (len(s_hits), len(c_hits)))
    check('self-test', nfail == 0 and nskip == 0)
    check('maps', len(kept) == 2304 and len(m['rejected']) == 0)
    check('S map', len(s_hits) == 1)
    check('C map', len(c_hits) == 1)
    check('Q map', len(q_hits) == 1 and names[q_hits[0]] == ('mx', 7, 0, -1))
    check('A0 on bonds 16 and 20', float(D.A0[16]) == 0.0 and float(D.A0[20]) == 0.0)
    wind = {}
    for b in (16, 18, 20):
        v = D.wind(b, 1)
        wind[b] = [int(i) for i in range(D.NF) if int(v[i]) != 0]
        log('wind %d 1 %s' % (b, fmt_set(wind[b])))
    STATE['wind'] = wind
    check('faces of 16', D.faces_of(16) == [8, 140])
    check('faces of 20', D.faces_of(20) == [10, 142])
    check('faces of 18', D.faces_of(18) == [9, 141])
    check('wind 16', wind[16] == [8, 140])
    check('wind 18', wind[18] == [9, 141])
    check('wind 20', wind[20] == [10, 142])
    ground0 = np.load(paths['GROUND_chiralA_H05.npy'])
    x00 = np.load(paths['PARKED_2x2.npy'])
    p30 = np.load(paths['PARKED_3x2_t060.npy'])
    check('ground buffer', D.buffer_hash(ground0) == BUF_GROUND)
    check('X0 buffer', D.buffer_hash(x00) == BUF_X0)
    check('P3 buffer', D.buffer_hash(p30) == BUF_P3)
    e1_hits = [i for i, nm in enumerate(names) if nm == ('e', 1, 0, -1)]
    check('e1 map', len(e1_hits) == 1)
    carry_rows = []
    if len(s_hits) == 1 and len(e1_hits) == 1:
        for label, gi in (('S', s_hits[0]), ('(e, 1, 0, -1)', e1_hits[0])):
            g = kept[gi]
            sgn = g['o'] * g['eps']
            for b in (16, 18, 20):
                dest = int(g['bp'][b])
                cells = [int(i) for i in range(D.NF) if int(D.wind(dest, 1)[i]) != 0]
                row = (label, b, dest, float(sgn[b]), cells)
                carry_rows.append(row)
                log('carry %s bond %d -> %d sign %+.0f cells %s' % (
                    label, b, dest, float(sgn[b]), fmt_set(cells)))
        check('S carries 20 to 18', int(kept[s_hits[0]]['bp'][20]) == 18)
        check('(e, 1, 0, -1) carries 16 to 18', int(kept[e1_hits[0]]['bp'][16]) == 18)
    else:
        check('S carries 20 to 18', False)
        check('(e, 1, 0, -1) carries 16 to 18', False)
    STATE['carries'] = carry_rows
    for who, ph0 in (('P3', p30), ('ground', ground0)):
        for phase, exp in LOAD_E[who].items():
            A, w = setting_for(18, phase)
            got = D.energy(ph0, A, w)
            check('loaded %s %s' % (who, phase), abs(got - exp) < 1e-9)
            log('loaded %s %s %.15f' % (who, phase, got))
    STATE['checks'] = checks
    if not all(ok for _, ok in checks):
        STATE['letter0'] = False
        STATE['seconds'] = time.time() - t0
        write_outcome(render())
        print('LETTER0 MISS', flush=True)
        print('FAILED', flush=True)
        return
    Smap = kept[s_hits[0]]
    Cmap = kept[c_hits[0]]
    Qmap = kept[q_hits[0]]
    # DECLARED CHANGE (c): settle P3, then C(P3). No other start is relaxed.
    # The control below is the one bond-16 relax. Bond 18 waits until letter 0 holds.
    def snap_a0():
        STATE['a0_n'] = A0_SEEN['n']
        STATE['a0_bad'] = A0_SEEN['bad']
        log('A0 calls %d bad %d' % (A0_SEEN['n'], A0_SEEN['bad']))

    def stop0():
        snap_a0()
        STATE['letter0'] = False
        STATE['letter1_ran'] = False
        STATE['seconds'] = time.time() - t0
        STATE['checks'] = checks
        write_outcome(render())
        print('LETTER0 MISS', flush=True)
        print('FAILED', flush=True)

    g_chi = D.chi(ground0, pass_A0())
    p_rec, p_ph = settle_one(p30, 'P3', g_chi)
    check('settled P3', (
        abs(p_rec['E'] - (-199.673205267194)) < 1e-9
        and list(p_rec['rel']) == [8, 9, 10, 140, 141, 142]
        and p_rec['steps'] == 80
        and p_rec['converged'] and (not p_rec['chi_fail']) and (not p_rec['nudge_stop'])))
    log('settled P3 E %.12f set %s g %.3e steps %d' % (
        p_rec['E'], fmt_set(p_rec['rel']), p_rec['g_all'], p_rec['steps']))
    cg_chi = D.chi(ACT(Cmap, ground0), pass_A0())
    cp_rec, cp_ph = settle_one(ACT(Cmap, p_ph), 'C(P3)', cg_chi)
    chi_neg = np.array_equal(cp_rec['chi'], -p_rec['chi'])
    check('settled C(P3)', (
        abs(cp_rec['E'] - p_rec['E']) < 1e-9
        and list(cp_rec['rel']) == list(p_rec['rel'])
        and cp_rec['steps'] == 0
        and chi_neg
        and cp_rec['converged'] and (not cp_rec['chi_fail']) and (not cp_rec['nudge_stop'])))
    log('settled C(P3) E %.12f set %s steps %d chi_negative %s' % (
        cp_rec['E'], fmt_set(cp_rec['rel']), cp_rec['steps'], chi_neg))
    STATE['settled_order'] = [('P3', p_rec), ('C(P3)', cp_rec)]
    maps4 = []
    name_ok = True
    for nm in STAB_NAMES:
        hits = [i for i, n in enumerate(names) if n == nm]
        if len(hits) != 1:
            name_ok = False
            break
        maps4.append((nm, kept[hits[0]]))
    check('stabiliser names', name_ok and len(maps4) == 4)
    if name_ok:
        close = []
        for i, g in enumerate(kept):
            if gap_under(g, p_ph, p_ph) < 1e-4:
                close.append(names[i])
        check('stabiliser count', set(close) == set(STAB_NAMES))
        log('stabiliser %s' % [map_label(nm) for nm in close])
        for nm, g in maps4:
            sgn = float((g['o'] * g['eps'])[18])
            check('bond 18 %s' % map_label(nm), int(g['bp'][18]) == 18 and sgn > 0.0)
    check('A0 calls', A0_SEEN['bad'] == 0 and A0_SEEN['n'] > 0)
    STATE['checks'] = checks
    if not all(ok for _, ok in checks):
        stop0()
        return
    phases16 = run_bond(p_ph, 16, g_chi, False, 'P3', maps4)
    cat16 = category_of('P3', p_rec, phases16, p_rec)
    notes16 = control_notes({'phases': phases16, 'category': cat16})
    STATE['control'] = {'phases': phases16, 'category': cat16, 'notes': notes16}
    for note in notes16:
        log('control %s' % note)
    check('control', not notes16)
    check('A0 calls after control', A0_SEEN['bad'] == 0)
    STATE['checks'] = checks
    STATE['letter0'] = all(ok for _, ok in checks)
    snap_a0()
    print('LETTER0 %s' % ('HOLD' if STATE['letter0'] else 'MISS'), flush=True)
    if not STATE['letter0']:
        STATE['letter1_ran'] = False
        STATE['seconds'] = time.time() - t0
        write_outcome(render())
        print('FAILED', flush=True)
        return
    runs = {}
    run_order = []
    for uname, uph, uside, uref, ustart in (
            ('P3', p_ph, False, g_chi, p_rec),
            ('C(P3)', cp_ph, True, cg_chi, cp_rec)):
        phases = run_bond(uph, 18, uref, uside, uname, maps4)
        cat, first = category_middle(phases, ustart, maps4)
        run = {'phases': phases, 'category': cat, 'sym_first': first, 'stopped': len(phases) < 3}
        runs[uname] = {18: run}
        run_order.append((uname, 18, run))
        log('category %s bond 18 %s' % (uname, cat))
    STATE['run_order'] = run_order
    ok1, notes1 = score_letter1({'P3': runs['P3'], 'C(P3)': runs['C(P3)']})
    STATE['letter1_ran'] = True
    STATE['letter1'] = ok1 and A0_SEEN['bad'] == 0
    STATE['letter1_notes'] = notes1
    print('LETTER1 %s' % ('HOLD' if STATE['letter1'] else 'MISS'), flush=True)
    if not STATE['letter1']:
        snap_a0()
        STATE['seconds'] = time.time() - t0
        write_outcome(render())
        print('FAILED', flush=True)
        return
    pairs = []
    ok2 = True
    in_notes = setting_notes(p_ph, maps4)
    in_row = {
        'title': 'settled P3 and the bond-18 settings',
        'ok': not in_notes,
        'notes': in_notes,
        'steps': 'no relax',
    }
    pairs.append(in_row)
    if in_notes:
        ok2 = False
    log('pair %s %s' % (in_row['title'], 'HOLD' if in_row['ok'] else 'MISS'))
    c_notes = compare_runs(Cmap, runs['P3'][18], runs['C(P3)'][18], 'C')
    c_row = {
        'title': 'C P3 bond 18 vs C(P3) bond 18',
        'ok': not c_notes,
        'notes': c_notes,
        'steps': pair_steps(runs['C(P3)'][18], runs['P3'][18], 'C'),
    }
    pairs.append(c_row)
    if c_notes:
        ok2 = False
    log('pair %s %s' % (c_row['title'], 'HOLD' if c_row['ok'] else 'MISS'))
    if A0_SEEN['bad'] != 0:
        ok2 = False
    STATE['letter2_ran'] = True
    STATE['letter2'] = ok2
    STATE['pairs'] = pairs
    print('LETTER2 %s' % ('HOLD' if ok2 else 'MISS'), flush=True)
    if not ok2:
        snap_a0()
        STATE['seconds'] = time.time() - t0
        write_outcome(render())
        print('FAILED', flush=True)
        return
    ok3, rows, hits, misses, excluded = score_letter3(runs['P3'][18])
    STATE['letter3_ran'] = True
    STATE['letter3'] = ok3
    STATE['rows'] = rows
    STATE['hits'] = hits
    STATE['misses'] = misses
    STATE['excluded'] = excluded
    print('LETTER3 %s' % ('HOLD' if ok3 else 'MISS'), flush=True)
    snap_a0()
    STATE['seconds'] = time.time() - t0
    STATE['checks'] = checks
    write_outcome(render())
    held = bool(STATE['letter0'] and STATE['letter1'] and STATE['letter2'] and STATE['letter3'])
    print('DONE' if held else 'FAILED', flush=True)
    log('seconds %.1f held %s' % (STATE['seconds'], held))


def wordcheck():
    errs = []
    if not lattice_shift([9, 10, 141, 142], [10, 11, 142, 143]):
        errs.append('shift x+1')
    if lattice_shift([9, 10, 141, 142], [9, 10, 141, 142]):
        errs.append('shift zero')
    if lattice_shift([], [1]):
        errs.append('shift empty')
    if lattice_shift([9, 10], [9, 11]):
        errs.append('shift nonmatch')
    if not on_cut_deg(180.0) or not on_cut_deg(-180.0) or not on_cut_deg(179.99995):
        errs.append('cut edge')
    if on_cut_deg(0.0) or on_cut_deg(90.0) or on_cut_deg(179.0):
        errs.append('cut far')
    def phases(cat_ph, closed_cut=False, conv=True, stop=False, rel=None, E=-1.0, phase_rel=None):
        rel = [] if rel is None else rel
        prel = rel if phase_rel is None else phase_rel
        op = {'phase': 'open', 'converged': conv, 'nudge_stop': stop, 'degenerate': False,
              'on_cut': False, 'rel': prel, 'E': E, 'ph': cat_ph}
        cl = {'phase': 'closed', 'converged': conv, 'nudge_stop': False, 'degenerate': False,
              'on_cut': closed_cut, 'rel': prel, 'E': E, 'ph': cat_ph}
        pk = {'phase': 'parked', 'converged': conv, 'nudge_stop': False, 'degenerate': False,
              'on_cut': False, 'rel': prel, 'E': E, 'ph': cat_ph}
        return [op, cl, pk]
    start = {'rel': [9, 10, 141, 142], 'E': -200.455783854094, 'ph': 0}
    p3 = {'rel': [8, 9, 10, 140, 141, 142], 'E': -199.673205267194, 'ph': 0}
    if category_of('X0', start, phases(0, rel=[9, 10, 141, 142], E=start['E']), p3) != 'No change':
        errs.append('no change')
    if category_of('X0', start, phases(1, rel=[9, 10, 141, 142], E=start['E']), p3) != 'Other rest':
        errs.append('same set other')
    if category_of('X0', start, phases(0, closed_cut=True, rel=[9, 10, 141, 142], E=start['E']), p3) != 'On-cut':
        errs.append('on cut')
    bad = phases(0, rel=[9, 10, 141, 142], E=start['E'])
    bad[0]['converged'] = False
    if category_of('X0', start, bad, p3) != 'Unclassified':
        errs.append('cap')
    if category_of('X0', start, phases(0, rel=p3['rel'], E=p3['E']), p3) != 'Restores':
        errs.append('restores')
    if category_of('ground', {'rel': [], 'E': -203.646752981719, 'ph': 0},
                   phases(0, rel=p3['rel'], E=p3['E']), p3) != 'Writes':
        errs.append('writes not restores')
    shifted = phases(0, rel=[10, 11, 142, 143], E=-1.0)
    if category_of('X0', start, shifted, p3) != 'Moves':
        errs.append('moves')
    if category_of('X0', start, phases(0, rel=[9, 10], E=-1.0), p3) != 'Erases':
        errs.append('erases')
    if category_of('ground', {'rel': [], 'E': -203.0, 'ph': 0},
                   phases(0, rel=[9], E=-1.0), p3) != 'Writes':
        errs.append('writes')
    if category_of('C(X0)', start, phases(0, rel=p3['rel'], E=p3['E']), p3) != 'Restores':
        errs.append('c restores')
    src_lines = []
    here = open(os.path.abspath(__file__), encoding='utf-8').read().splitlines()
    skip = False
    for line in here:
        if line.startswith('def banned_hits'):
            skip = True
            continue
        if skip:
            if line.startswith('def '):
                skip = False
            else:
                continue
        if 'B64' in line:
            continue
        src_lines.append(line)
    blob = '\n'.join(src_lines)
    if banned_hits(blob):
        errs.append('source word')
    STATE['script_hash'] = 'wordcheck'
    STATE['py'] = '0'
    STATE['npy'] = '0'
    STATE['seconds'] = 0.0
    STATE['letter0'] = True
    STATE['checks'] = [('sample', True)]
    STATE['wind'] = {16: [1], 18: [2], 20: [3]}
    A0_SEEN['n'] = 1
    A0_SEEN['bad'] = 0
    STATE['settled_order'] = [('ground', {
        'E': -203.646752981719, 'rel': [], 'index': 0, 'zero': 1, 'lam': 0.1,
        'g_all': 1e-12, 'steps': 0,
    })]
    sample_run = {
        'category': 'No change',
        'phases': [{
            'phase': 'open', 'steps': 1, 'steps_base': 1, 'steps_plus': None, 'steps_minus': None,
            'E': -1.0, 'rel': [], 'lam': 0.2, 'on_cut': False, 'converged': True, 'nudge_stop': False,
            'nudged': False, 'chi_fail': False, 'cut_ok': True, 'crossings': [],
            'cross_base': [], 'cross_plus': None, 'cross_minus': None,
            'faces': [[8, [[16, 45.0], [19, 1.0], [40, 2.0], [17, 3.0]]]],
            'nudge_ev0': None, 'nudge_ev1': None,
        }, {
            'phase': 'closed', 'steps': 2, 'steps_base': 1, 'steps_plus': 3, 'steps_minus': 4,
            'E': -1.0, 'rel': [9], 'lam': 0.2, 'on_cut': False, 'converged': True, 'nudge_stop': False,
            'nudged': True, 'chi_fail': False, 'cut_ok': True,
            'crossings': [{'fail': False, 'bond': 16, 'k': 1, 'target': 'X0'}],
            'cross_base': [], 'cross_plus': [{'fail': False, 'bond': 16, 'k': 1, 'target': 'X0'}],
            'cross_minus': [{'fail': False, 'bond': 16, 'k': -1, 'target': 'S(X0)'}],
            'faces': [[8, [[16, -180.0]]]],
            'nudge_ev0': 1e-4, 'nudge_ev1': 2e-4, 'E_plus': -1.0, 'E_minus': -1.0,
            'rel_plus': [9], 'rel_minus': [9],
        }, {
            'phase': 'parked', 'steps': 0, 'steps_base': 0, 'steps_plus': None, 'steps_minus': None,
            'E': -203.646752981719, 'rel': [], 'lam': 0.2, 'on_cut': False, 'converged': True,
            'nudge_stop': False, 'nudged': False, 'chi_fail': False, 'cut_ok': True,
            'crossings': [], 'cross_base': [], 'cross_plus': None, 'cross_minus': None,
            'faces': [], 'nudge_ev0': None, 'nudge_ev1': None,
        }],
    }
    STATE['letter1_ran'] = True
    STATE['letter1'] = True
    STATE['letter1_notes'] = []
    STATE['run_order'] = [('ground', 16, sample_run)]
    STATE['letter2_ran'] = True
    STATE['letter2'] = False
    STATE['pairs'] = [{'title': 'sample pair', 'ok': False, 'notes': ['end'], 'steps': 'open base 1/1 plus None/None minus None/None'}]
    STATE['letter3_ran'] = True
    STATE['letter3'] = False
    STATE['hits'] = 1
    STATE['misses'] = 1
    STATE['excluded'] = 1
    STATE['rows'] = [(16, 'ground', 'No change', 'hit'), (16, 'X0', 'Writes', 'miss'), (20, 'P3', 'On-cut', 'excluded')]
    text = render()
    if banned_hits(text):
        errs.append('render word')
    if '\r' in text:
        errs.append('render cr')
    if errs:
        print('WORDCHECK MISS %d' % len(errs))
        for e in errs:
            print(e)
        return 1
    print('WORDCHECK HOLD')
    return 0


if __name__ == '__main__':
    if os.environ.get('PI_WORDCHECK') == '1':
        sys.exit(wordcheck())
    try:
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        try:
            if LOGF is not None:
                log('exception')
            STATE['seconds'] = time.time() - STATE.get('t0', time.time())
            write_outcome(render())
        except Exception:
            traceback.print_exc()
        print('FAILED', flush=True)
        raise
