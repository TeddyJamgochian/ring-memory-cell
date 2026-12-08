# restore cycle runner. Prediction efd2d6dabaa1f35e3070c6549df4312d514af386d5a18722d55f988467c2bd07
# Copied blocks are the exact source bytes, named below. The relax deletions are the ones in the letter.
import base64, hashlib, itertools, json, os, sys, tarfile, time, types
import numpy as np

PRED = r'C:\Users\Georg\wren-local\PREDICTION_restore_cycle.md'
SEAL = r'C:\Users\Georg\wren-local\lab\restore_cycle\SEALED'
PRED_HASH = 'efd2d6dabaa1f35e3070c6549df4312d514af386d5a18722d55f988467c2bd07'
DL = r'C:\Users\Georg\Downloads'
LOG = r'C:\Users\Georg\.grok\restore_cycle.log'
PHASES = r'C:\Users\Georg\.grok\restore_cycle_phases.jsonl'
OUT = r'C:\Users\Georg\wren-local\OUTCOME_restore_cycle.md'
CARD_B64 = 'IiIiCmRyYXdpbmdfY2FyZF92Mi5weSAtLSB0aGUgZHJhd2luZywgaXRzIGNvbnZlbnRpb25zLCBhbmQgYSBzZWxmLXRlc3QuICBMb2FkZWQgaW4gbGV0dGVyIDAuClJlcGxhY2VzIGRyYXdpbmdfY2FyZC5weSAoZDFkZmUzYWIpLCB3aGljaCBzdGFuZHMgdW5lZGl0ZWQ6IHNraXBwZWQgY2hlY2tzIGFyZSBub3cgcmVwb3J0ZWQgYXMKU0tJUFBFRCBhbmQgbmV2ZXIgY291bnRlZCBhcyBwYXNzZWQsIGFuZCB0aGUgY2xvc2UtZW5lcmd5IGdyb3VuZCBpcyBhZGRlZCB0byBLTk9XTi4KU2VsZi1jb250YWluZWQ6IHJlYnVpbGRzIHRoZSBkcmF3aW5nIGZyb20gY29udmVudGlvbnMsIGRlcGVuZHMgb24gbm8gb3RoZXIgc2NyaXB0LgpQdXJlIE51bVB5OyBTY2lQeSBpcyBibG9ja2VkIGF0IGltcG9ydC4gIE5vIGNsb2NrLCBubyB0ZW1wZXJhdHVyZSwgbm8gc3RlcC4KRXZlcnkgY29udmVudGlvbiBiZWxvdyBpcyBvbmUgYWxyZWFkeSB1c2VkIGluIGEgcnVuOyB0aGUgc291cmNlIGlzIG5hbWVkIGJlc2lkZSBpdC4KMzA4YTFjMDIgdW5zdGVwcGVkLgoiIiIKaW1wb3J0IHN5cywgaGFzaGxpYiwgbnVtcHkgYXMgbnAKc3lzLm1ldGFfcGF0aC5pbnNlcnQoMCwgdHlwZSgiQmxrIiwgKCksIHsKICAgICJmaW5kX21vZHVsZSI6IGxhbWJkYSBzLCBuLCBwPU5vbmU6IChfIGZvciBfIGluICgpKS50aHJvdyhJbXBvcnRFcnJvcigpKSBpZiBuLnNwbGl0KCcuJylbMF0gPT0gInNjaXB5IiBlbHNlIE5vbmUsCiAgICAiZmluZF9zcGVjIjogbGFtYmRhIHMsIG4sIHA9Tm9uZSwgdD1Ob25lOiAoXyBmb3IgXyBpbiAoKSkudGhyb3coSW1wb3J0RXJyb3IoKSkgaWYgbi5zcGxpdCgnLicpWzBdID09ICJzY2lweSIgZWxzZSBOb25lfSkoKSkKCiMgLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLSB0aGUgbGF0dGljZQpMID0gMTI7IE5TID0gTCAqIEwKZGVmIHNpZCh4LCB5KTogcmV0dXJuICh4ICUgTCkgKyBMICogKHkgJSBMKQpkZWYgSF8oeCwgeSk6IHJldHVybiAyICogc2lkKHgsIHkpICAgICAgICAgICMgaW50ZXJsZWF2ZWQgbnVtYmVyaW5nIChtaW5lKTogSCh4LHkpID0gMnMKZGVmIFZfKHgsIHkpOiByZXR1cm4gMiAqIHNpZCh4LCB5KSArIDEgICAgICAjICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgVih4LHkpID0gMnMrMQpUTCwgSEQsIEEwID0gW10sIFtdLCBbXQpmb3IgeSBpbiByYW5nZShMKToKICAgIGZvciB4IGluIHJhbmdlKEwpOgogICAgICAgIFRMLmFwcGVuZChzaWQoeCwgeSkpOyBIRC5hcHBlbmQoc2lkKHggKyAxLCB5KSk7IEEwLmFwcGVuZCgwLjApICAgICAgICAgICMgSCh4LHkpCiAgICAgICAgVEwuYXBwZW5kKHNpZCh4LCB5KSk7IEhELmFwcGVuZChzaWQoeCwgeSArIDEpKTsgQTAuYXBwZW5kKG5wLnBpICogeCkgICAgIyBWKHgseSksIExhbmRhdQpUTCA9IG5wLmFycmF5KFRMKTsgSEQgPSBucC5hcnJheShIRCk7IEEwID0gbnAuYXJyYXkoQTApOyBOQiA9IGxlbihBMCkKQm0gPSBucC56ZXJvcygoTkIsIE5TKSk7IEJtW25wLmFyYW5nZShOQiksIEhEXSA9IDEuMDsgQm1bbnAuYXJhbmdlKE5CKSwgVExdID0gLTEuMApGQUNFID0gWyhIXyh4LCB5KSwgVl8oeCArIDEsIHkpLCBIXyh4LCB5ICsgMSksIFZfKHgsIHkpKSBmb3IgeSBpbiByYW5nZShMKSBmb3IgeCBpbiByYW5nZShMKV0KU0dOID0gbnAuYXJyYXkoWzEuLCAxLiwgLTEuLCAtMS5dKTsgTkYgPSBsZW4oRkFDRSkKRk0gPSBucC56ZXJvcygoTkIsIE5GKSkKZm9yIGYsIGJzIGluIGVudW1lcmF0ZShGQUNFKToKICAgIGZvciBrLCBiIGluIGVudW1lcmF0ZShicyk6IEZNW2IsIGZdICs9IFNHTltrXQpkZWYgY2VsbHh5KGMpOiByZXR1cm4gKGMgJSBMLCBjIC8vIEwpCmRlZiBib25kX25hbWUoYik6IHJldHVybiAoJ0goJWQsJWQpJyBpZiBiICUgMiA9PSAwIGVsc2UgJ1YoJWQsJWQpJykgJSBjZWxseHkoYiAvLyAyKQpkZWYgZmFjZXNfb2YoYik6IHJldHVybiBbYyBmb3IgYyBpbiByYW5nZShORikgaWYgYiBpbiBGQUNFW2NdXQpkZWYgZmFjZV9zaWduKGIsIGMpOiByZXR1cm4gZmxvYXQoU0dOW2xpc3QoRkFDRVtjXSkuaW5kZXgoYildKQoKIyBvdGhlciB3aW5kb3cncyBibG9jayBudW1iZXJpbmc6IEggPSB4ICsgMTJ5LCBWID0gMTQ0ICsgeCArIDEyeSwgdGhlaXIgc2l0ZSA9IG1pbmUgKyAoOCwgNikKZGVmIHRvX2Jsb2NrKGIpOgogICAgeCwgeSA9IGNlbGx4eShiIC8vIDIpOyB4cCwgeXAgPSAoeCArIDgpICUgTCwgKHkgKyA2KSAlIEwKICAgIHJldHVybiAoeHAgKyBMICogeXApIGlmIGIgJSAyID09IDAgZWxzZSAoMTQ0ICsgeHAgKyBMICogeXApCgojIC0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0gdGhlIGVuZXJneQpIX1BBUksgPSAwLjU7IE0gPSAxNgpkZWYgZjE2KHQpOiAgIHJldHVybiAoKDEgLSBucC5jb3ModCkpIC8gMikgKiogTQpkZWYgZjE2cCh0KTogIHUgPSAoMSAtIG5wLmNvcyh0KSkgLyAyOyByZXR1cm4gTSAqIHUgKiogKE0gLSAxKSAqIG5wLnNpbih0KSAvIDIKZGVmIGYxNnBwKHQpOgogICAgdSA9ICgxIC0gbnAuY29zKHQpKSAvIDIKICAgIHJldHVybiBNICogKE0gLSAxKSAqIHUgKiogKE0gLSAyKSAqIChucC5zaW4odCkgLyAyKSAqKiAyICsgTSAqIHUgKiogKE0gLSAxKSAqIG5wLmNvcyh0KSAvIDIKR0FURSA9IDE2ICAgICAgICAgICAgICAgICAgICAgICAjIG15IDE2ID0gSCg4LDApID0gdGhlaXIgNzYgPSBIKDQsNikKZGVmIHNldHRpbmcobmFtZSwgYT0wLjYwKToKICAgICIiInBhcmtlZDogQTAsIGV2ZXJ5IGJvbmQgY2hhcmdlZC4gICBvcGVuX2dhdGU6IEFbMTZdIC09IGEsIGJvbmQgMTYgYXQgbG9jYWwgSCA9IDAuCiAgICAgICBjbG9zZTogQVsxNl0gLT0gYSwgZXZlcnkgYm9uZCBjaGFyZ2VkIChnYXRlIHJlc3RvcmVkLCB0aWx0IG9uKS4gICAgICAgICAgKGNsb2NrLCBzdGVwIDIpIiIiCiAgICBBID0gQTAuY29weSgpOyB3ID0gbnAub25lcyhOQikKICAgIGlmIG5hbWUgaW4gKCdvcGVuX2dhdGUnLCAnY2xvc2UnKTogQVtHQVRFXSAtPSBhCiAgICBpZiBuYW1lID09ICdvcGVuX2dhdGUnOiB3W0dBVEVdID0gMC4wCiAgICBpZiBuYW1lIG5vdCBpbiAoJ3BhcmtlZCcsICdvcGVuX2dhdGUnLCAnY2xvc2UnKTogcmFpc2UgVmFsdWVFcnJvcihuYW1lKQogICAgcmV0dXJuIEEsIHcKZGVmIHdyYXAoeCk6IHJldHVybiAoeCArIG5wLnBpKSAlICgyICogbnAucGkpIC0gbnAucGkKZGVmIHJhdyhwaCwgQSk6IHJldHVybiBwaCBAIEJtLlQgLSBBICAgICAgICAgICAgICAgICAgICAgICMgcmF3IHRoZXRhX2IgPSBwaGlfSEQgLSBwaGlfVEwgLSBBX2IKZGVmIGVuZXJneShwaCwgQSwgdyk6CiAgICB0ID0gcmF3KHBoLCBBKTsgcmV0dXJuIGZsb2F0KG5wLnN1bSgtbnAuY29zKHQpICsgSF9QQVJLICogdyAqIGYxNih0KSkpCmRlZiBncmFkKHBoLCBBLCB3KToKICAgIHQgPSByYXcocGgsIEEpOyByZXR1cm4gKG5wLnNpbih0KSArIEhfUEFSSyAqIHcgKiBmMTZwKHQpKSBAIEJtCmRlZiBoZXNzKHBoLCBBLCB3KToKICAgIHQgPSByYXcocGgsIEEpOyBrID0gbnAuY29zKHQpICsgSF9QQVJLICogdyAqIGYxNnBwKHQpOyByZXR1cm4gQm0uVCBAIChrWzosIE5vbmVdICogQm0pCmRlZiBjaGkocGgsIEEpOiAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAjIHJvdW5kZWQgd3JhcHBlZCBmYWNlIHN1bSAvIHBpICAgKHJhY2UgZmlsZSkKICAgIHJldHVybiBucC5yaW50KCh3cmFwKHJhdyhwaCwgQSkpIEAgRk0pIC8gbnAucGkpLmFzdHlwZShpbnQpCmRlZiBmYWNlX3N1bXMocGgsIEEpOiByZXR1cm4gKHdyYXAocmF3KHBoLCBBKSkgQCBGTSkgLyBucC5waSAgICMgYmVmb3JlIHJvdW5kaW5nCmRlZiBtYXJnaW4oYSk6IHJldHVybiAwLjUgLSBhIC8gbnAucGkgICAgICAgICAgICAgICAgICAgICAjIGZhY2VzIG9mIHRoZSB0aWx0ZWQgYm9uZCAgIChOT1RFX2tpbmRsaW5nKQpkZWYgaW5kZXhfemVybyhwaCwgQSwgdywgdG9sPTFlLTkpOgogICAgZXYgPSBucC5saW5hbGcuZWlndmFsc2goaGVzcyhwaCwgQSwgdykpOyByZXR1cm4gaW50KChldiA8IC10b2wpLnN1bSgpKSwgaW50KChucC5hYnMoZXYpIDw9IHRvbCkuc3VtKCkpCmRlZiBidWZmZXJfaGFzaChwaCk6IHJldHVybiBoYXNobGliLnNoYTI1NihucC5hc2NvbnRpZ3VvdXNhcnJheShwaCwgZHR5cGU9bnAuZmxvYXQ2NCkudG9ieXRlcygpKS5oZXhkaWdlc3QoKQpGUkVFID0gbnAuYXJhbmdlKDEsIE5TKSAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgIyBzaXRlIDAgZnJvemVuIGF0IHRoZSBMT0FERUQgc3RhdGUncyBvd24gcGhpXzAKCiMgLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLSBwaW5zLCBsYW1iZGEsIHBsYWNlbWVudApkZWYgbGFtKHBoLCBBLCB3LCBiKToKICAgICIiImxhbWJkYSA9IC0oYi5nKS8oYi5iKSBvbiB0aGUgZnJlZSBibG9jayA9IChnX1RMIC0gZ19IRCkvMi4gIEZSRUUtRkxPVyBjb252ZW50aW9uOgogICAgICAgbGFtYmRhID4gMCBtZWFucyBmcmVlIGZsb3cgd291bGQgUkFJU0UgYidzIHJhdyBsaWZ0LiAgQXQgYSBjb25zdHJhaW5lZCByZXN0IGxhbWJkYSA9IC1kRS9kcy4KICAgICAgIChzaWduIGxpbmUgc2V0IGZvciB0aGUgYm9uZC0yMCBwaW47IHVzZWQgaW4gT1VUQ09NRV9saXBfaGVpZ2h0LikgIFRoZSBwaW4ncyBvd24gZm9yY2UgaXMgLWxhbWJkYS4iIiIKICAgIGJmID0gQm1bYiwgRlJFRV07IGcgPSBncmFkKHBoLCBBLCB3KVtGUkVFXTsgcmV0dXJuIGZsb2F0KC0oYmYgQCBnKSAvIChiZiBAIGJmKSkKZGVmIHBsYWNlKHBoLCBBLCBiLCBzX3JhZCk6CiAgICAiIiJDYXJkIGRlZmF1bHQgcGxhY2VtZW50OiB0aGUgbWluaW1hbC1ub3JtIG1vdmUgb250byByYXcgdGhldGFfYiA9IHMsIC0rZGVsdGEvMiBvbiBiJ3MgdHdvIGVuZAogICAgICAgc2l0ZXMuICBBIGZpbGUgdGhhdCBtb3ZlcyB0aGUgc2l0ZXMgYW55IG90aGVyIHdheSBtdXN0IHNheSBzby4iIiIKICAgIGJmID0gQm1bYiwgRlJFRV07IHEgPSBwaC5jb3B5KCk7IHFbRlJFRV0gKz0gKHNfcmFkIC0gZmxvYXQoQm1bYl0gQCBwaCAtIEFbYl0pKSAqIGJmIC8gKGJmIEAgYmYpCiAgICByZXR1cm4gcQoKIyAtLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tIHdpbmRpbmdzIGFuZCBsb29wcwpkZWYgd2luZChiLCBrKToKICAgICIiImNoaSBjaGFuZ2UgZnJvbSB3aW5kaW5nIGJvbmQgYiBieSBrOiAtMmsqc19iYyBvbiBlYWNoIG9mIGl0cyB0d28gZmFjZXMuICBMaWZ0IFVQIHRocm91Z2ggcGkgPSBrID0gKzEuIiIiCiAgICB2ID0gbnAuemVyb3MoTkYsIGludCkKICAgIGZvciBjIGluIGZhY2VzX29mKGIpOiB2W2NdIC09IDIgKiBrICogaW50KGZhY2Vfc2lnbihiLCBjKSkKICAgIHJldHVybiB2CmRlZiBsb29wcyhwaCk6CiAgICAiIiJjZW5zdXMgbG9vcCB3aW5kaW5nczogd3JhcHBlZCBTSVRFLXBoYXNlIGRpZmZlcmVuY2VzLCBubyBBLCAxMiByb3dzIGFuZCAxMiBjb2x1bW5zLiIiIgogICAgd3ggPSBbaW50KG5wLnJpbnQoc3VtKHdyYXAocGhbc2lkKHggKyAxLCB5KV0gLSBwaFtzaWQoeCwgeSldKSBmb3IgeCBpbiByYW5nZShMKSkgLyAoMiAqIG5wLnBpKSkpIGZvciB5IGluIHJhbmdlKEwpXQogICAgd3kgPSBbaW50KG5wLnJpbnQoc3VtKHdyYXAocGhbc2lkKHgsIHkgKyAxKV0gLSBwaFtzaWQoeCwgeSldKSBmb3IgeSBpbiByYW5nZShMKSkgLyAoMiAqIG5wLnBpKSkpIGZvciB4IGluIHJhbmdlKEwpXQogICAgcmV0dXJuIHd4LCB3eQoKIyAtLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tIGtub3duIHN0YXRlcyAoc2hpcHBlZCkKQklUID0gWzksIDEwLCAxNDEsIDE0Ml07IFRIUkVFID0gWzgsIDksIDEwLCAxNDAsIDE0MSwgMTQyXQpLTk9XTiA9IHsgICAjIG5hbWU6IChmaWxlLCBidWZmZXIgcHJlZml4LCBzZXR0aW5nLCBFLCBkaWZmZXJlbmNlIHNldCkKICAnZ3JvdW5kJzogICAgKCdHUk9VTkRfY2hpcmFsQV9IMDUubnB5JywgICAgICAgICcwZGFiY2ZjMmU5N2Q0ZmQ4JywgJ3BhcmtlZCcsIC0yMDMuNjQ2NzUyOTgxNzE5MjMsIFtdKSwKICAnY2xvc2VfMngyJzogKCdDTE9TRV9yZXN0XzJ4Ml90MDYwLm5weScsICAgICAgICcyOTk4ODgxYWY5MzU1MTkxJywgJ2Nsb3NlJywgIC0xOTkuODY4NTE1MzIyNDAyMTIsIEJJVCksCiAgJ2Nsb3NlXzN4Mic6ICgnQ0xPU0VfcmVzdF8zeDJfdDA2MC5ucHknLCAgICAgICAnODJiYzBkY2RhZGEwODljNCcsICdjbG9zZScsICAtMjAwLjI0NDA1MjE2NTM5NDU1LCBUSFJFRSksCiAgJ29wZW5fM3gyJzogICgnTElQX2RlcGFydHVyZV8zeDJfdDA2MC5ucHknLCAgICAnODE2M2FiYWQyOWUwYWZlMycsICdvcGVuX2dhdGUnLCAtMjAwLjI0NDA1NzQxOTYxMTM4LCBUSFJFRSksCiAgJ2Nsb3NlX2dyb3VuZCc6ICgnR1JPVU5EX2Nsb3NlX3QwNjAubnB5JywgICAgICAnN2QwODcyYTk0MmQzZTI1MCcsICdjbG9zZScsICAtMjAzLjE2Mjg2MjcyOTk5NzU2LCBbXSksCn0KX2NoaUEgPSBOb25lCmRlZiBjaGlBKHBhdGg9J0dST1VORF9jaGlyYWxBX0gwNS5ucHknKToKICAgIGdsb2JhbCBfY2hpQQogICAgaWYgX2NoaUEgaXMgTm9uZTogX2NoaUEgPSBjaGkobnAubG9hZChwYXRoKSwgQTApCiAgICByZXR1cm4gX2NoaUEKZGVmIGRzZXQocGgsIEEpOiBjID0gY2hpKHBoLCBBKTsgYSA9IGNoaUEoKTsgcmV0dXJuIFtpbnQoaykgZm9yIGsgaW4gcmFuZ2UoTkYpIGlmIGNba10gIT0gYVtrXV0KCiMgLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLS0tLSBzZWxmLXRlc3QKZGVmIHNlbGZ0ZXN0KGZvbGRlcj0nLicpOgogICAgIiIiUmV0dXJucyAobmFtZSwgJ1BBU1MnfCdGQUlMJ3wnU0tJUCcpLiAgQSBjaGVjayB3aG9zZSBhcnJheSBpcyBhYnNlbnQgaXMgU0tJUCwgbmV2ZXIgUEFTUy4iIiIKICAgIGltcG9ydCBvcwogICAgb3V0ID0gW10KICAgIGRlZiBvayhuYW1lLCBjb25kKTogb3V0LmFwcGVuZCgobmFtZSwgJ1BBU1MnIGlmIGNvbmQgZWxzZSAnRkFJTCcpKTsgcmV0dXJuIGNvbmQKICAgIGRlZiBza2lwKG5hbWUpOiBvdXQuYXBwZW5kKChuYW1lLCAnU0tJUCcpKQogICAgb2soJ2V2ZXJ5IGJvbmQgaW4gZXhhY3RseSB0d28gZmFjZXMsIG9wcG9zaXRlIHNpZ25zJywKICAgICAgIGFsbChsZW4oZmFjZXNfb2YoYikpID09IDIgYW5kIHN1bShmYWNlX3NpZ24oYiwgYykgZm9yIGMgaW4gZmFjZXNfb2YoYikpID09IDAgZm9yIGIgaW4gcmFuZ2UoTkIpKSkKICAgIG9rKCdib25kIDE2ID0gSCg4LDApLCBmYWNlcyBbOCwxNDBdJywgIGJvbmRfbmFtZSgxNikgPT0gJ0goOCwwKScgYW5kIGZhY2VzX29mKDE2KSA9PSBbOCwgMTQwXSkKICAgIG9rKCdib25kIDE4ID0gSCg5LDApLCBmYWNlcyBbOSwxNDFdJywgIGJvbmRfbmFtZSgxOCkgPT0gJ0goOSwwKScgYW5kIGZhY2VzX29mKDE4KSA9PSBbOSwgMTQxXSkKICAgIG9rKCdib25kIDIwID0gSCgxMCwwKSwgZmFjZXMgWzEwLDE0Ml0nLCBib25kX25hbWUoMjApID09ICdIKDEwLDApJyBhbmQgZmFjZXNfb2YoMjApID09IFsxMCwgMTQyXSkKICAgIG9rKCdibG9jayBudW1iZXJpbmc6IG15IDE2IC0+IHRoZWlyIDc2LCBteSAyMCAtPiB0aGVpciA3OCcsIHRvX2Jsb2NrKDE2KSA9PSA3NiBhbmQgdG9fYmxvY2soMjApID09IDc4KQogICAgb2soJ3JhdyB0aGV0YV8xNiA9IHBoaV85IC0gcGhpXzggLSBBXzE2JywgVExbMTZdID09IDggYW5kIEhEWzE2XSA9PSA5KQogICAgb2soJ21hcmdpbnMgMC41IC0gYS9waScsIG5wLmFsbGNsb3NlKFttYXJnaW4oYSkgZm9yIGEgaW4gKDAuNjAsIDAuNzAsIDAuOTAsIDEuMjApXSwKICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICAgICBbMC4zMDkwMTQwNywgMC4yNzcxODMwOCwgMC4yMTM1MjExMCwgMC4xMTgwMjgxNF0sIGF0b2w9MWUtOCkpCiAgICBjd2QgPSBvcy5nZXRjd2QoKTsgb3MuY2hkaXIoZm9sZGVyKQogICAgdHJ5OgogICAgICAgIGhhdmVfZ3JvdW5kID0gb3MucGF0aC5leGlzdHMoS05PV05bJ2dyb3VuZCddWzBdKQogICAgICAgIGZvciBubSwgKGYsIHByZSwgc3QsIEUsIGRzKSBpbiBLTk9XTi5pdGVtcygpOgogICAgICAgICAgICBuYW1lcyA9IFsnJXM6IGJ1ZmZlciAlcycgJSAobm0sIHByZSksICclczogRSAlLjE0ZicgJSAobm0sIEUpLCAnJXM6IHNldCAlcycgJSAobm0sIGRzKSwKICAgICAgICAgICAgICAgICAgICAgJyVzOiByZXN0LCBpbmRleCAwLCBvbmUgemVybyBtb2RlJyAlIG5tXQogICAgICAgICAgICBpZiBub3QgKG9zLnBhdGguZXhpc3RzKGYpIGFuZCBoYXZlX2dyb3VuZCk6CiAgICAgICAgICAgICAgICBmb3IgbiBpbiBuYW1lczogc2tpcChuKQogICAgICAgICAgICAgICAgY29udGludWUKICAgICAgICAgICAgWCA9IG5wLmxvYWQoZik7IEEsIHcgPSBzZXR0aW5nKHN0KQogICAgICAgICAgICBvayhuYW1lc1swXSwgYnVmZmVyX2hhc2goWClbOjE2XSA9PSBwcmUpCiAgICAgICAgICAgIG9rKG5hbWVzWzFdLCBhYnMoZW5lcmd5KFgsIEEsIHcpIC0gRSkgPCAxZS05KQogICAgICAgICAgICBvayhuYW1lc1syXSwgZHNldChYLCBBKSA9PSBkcykKICAgICAgICAgICAgb2sobmFtZXNbM10sIG5wLmFicyhncmFkKFgsIEEsIHcpW0ZSRUVdKS5tYXgoKSA8IDFlLTkgYW5kIGluZGV4X3plcm8oWCwgQSwgdykgPT0gKDAsIDEpKQogICAgICAgIGNvbXAgPSBbJ2dyb3VuZCAtPiAyeDIgPSB3aW5kKDE4LC0xKSArIHdpbmQoMjAsKzEpJywgJzJ4MiAtPiAzeDIgPSB3aW5kKDE2LCsxKScsCiAgICAgICAgICAgICAgICAnY2xvc2UgMngyIHJhdyB0aGV0YV8xNiA9IC0yNDEuNDg2MjA5MjczNjMwNDQgZGVnJywgJ2Nsb3NlIDN4MiByYXcgdGhldGFfMTYgPSAtODguNjc1OTU5MDQ0Mzg0OSBkZWcnLAogICAgICAgICAgICAgICAgJ2xvb3BzOiAyeDIgYWxsIHplcm8sIDN4MiB3eChyb3cgMCkgPSAtMSddCiAgICAgICAgaWYgaGF2ZV9ncm91bmQgYW5kIG9zLnBhdGguZXhpc3RzKEtOT1dOWydjbG9zZV8yeDInXVswXSkgYW5kIG9zLnBhdGguZXhpc3RzKEtOT1dOWydjbG9zZV8zeDInXVswXSk6CiAgICAgICAgICAgIEEsIHcgPSBzZXR0aW5nKCdjbG9zZScpOyBQID0gbnAubG9hZChLTk9XTlsnY2xvc2VfMngyJ11bMF0pOyBRID0gbnAubG9hZChLTk9XTlsnY2xvc2VfM3gyJ11bMF0pCiAgICAgICAgICAgIGcgPSBjaGkobnAubG9hZChLTk9XTlsnZ3JvdW5kJ11bMF0pLCBBMCkKICAgICAgICAgICAgb2soY29tcFswXSwgbnAuYXJyYXlfZXF1YWwoY2hpKFAsIEEpIC0gZywgd2luZCgxOCwgLTEpICsgd2luZCgyMCwgKzEpKSkKICAgICAgICAgICAgb2soY29tcFsxXSwgbnAuYXJyYXlfZXF1YWwoY2hpKFEsIEEpIC0gY2hpKFAsIEEpLCB3aW5kKDE2LCArMSkpKQogICAgICAgICAgICBvayhjb21wWzJdLCBhYnMobnAuZGVncmVlcyhyYXcoUCwgQSlbMTZdKSAtICgtMjQxLjQ4NjIwOTI3MzYzMDQ0KSkgPCAxZS05KQogICAgICAgICAgICBvayhjb21wWzNdLCBhYnMobnAuZGVncmVlcyhyYXcoUSwgQSlbMTZdKSAtICgtODguNjc1OTU5MDQ0Mzg0OSkpIDwgMWUtOSkKICAgICAgICAgICAgb2soY29tcFs0XSwgbG9vcHMoUCkgPT0gKFswXSAqIDEyLCBbMF0gKiAxMikgYW5kIGxvb3BzKFEpWzBdWzBdID09IC0xIGFuZCBzdW0obWFwKGFicywgbG9vcHMoUSlbMF1bMTpdKSkgPT0gMCkKICAgICAgICBlbHNlOgogICAgICAgICAgICBmb3IgbiBpbiBjb21wOiBza2lwKG4pCiAgICBmaW5hbGx5OgogICAgICAgIG9zLmNoZGlyKGN3ZCkKICAgIHJldHVybiBvdXQKCmlmIF9fbmFtZV9fID09ICdfX21haW5fXyc6CiAgICByZXMgPSBzZWxmdGVzdChzeXMuYXJndlsxXSBpZiBsZW4oc3lzLmFyZ3YpID4gMSBlbHNlICcuJykKICAgIGZvciBuLCByIGluIHJlczogcHJpbnQoJyUtNXMgJXMnICUgKHIsIG4pKQogICAgUF8sIEZfLCBTXyA9IChzdW0oMSBmb3IgXywgciBpbiByZXMgaWYgciA9PSBrKSBmb3IgayBpbiAoJ1BBU1MnLCAnRkFJTCcsICdTS0lQJykpCiAgICBwcmludCgnJWQgUEFTUywgJWQgRkFJTCwgJWQgU0tJUFBFRCcgJSAoUF8sIEZfLCBTXykpCiAgICBwcmludCgnQUxMIFBBU1MnIGlmIEZfID09IDAgYW5kIFNfID09IDAgZWxzZSAoJ05PIEZBSUxVUkVTLCAlZCBTS0lQUEVEIC0tIG5vdCBhbGwgcGFzc2VkJyAlIFNfIGlmIEZfID09IDAgZWxzZSAnU09NRSBGQUlMJykpCg=='
SAME_B64 = 'IiIiU0FNRS5weSAtLSB3aGF0IFJFU1QgYW5kIFNBTUUgbWVhbiBvbiB0aGlzIGRyYXdpbmcsIGFuZCBub3RoaW5nIGVsc2UuCkxvYWRzIGRyYXdpbmdfY2FyZF92Mi5weSBhbmQgbm8gYXJyYXkuICBQdXJlIE51bVB5ICh0aGUgY2FyZCBibG9ja3MgU2NpUHkpLiAgVCA9IDAuICBObyBjbG9jay4KClJFU1QgICBJbiB0aGUgY2FyZCdzIHBhcmtlZCBzZXR0aW5nIChBMCwgZXZlcnkgYm9uZCBjaGFyZ2VkLCBIID0gMC41KTogfGRFL2RwaGl8IDwgMWUtOSBhdCBldmVyeQogICAgICAgc2l0ZSBleGNlcHQgc2l0ZSAwOyBIZXNzaWFuIGluZGV4IDA7IGV4YWN0bHkgb25lIGVpZ2VudmFsdWUgd2l0aCB8bGFtYmRhfCA8PSAxZS05LgoKU0FNRSAgIHxkRXwgPCAxZS05LCBhbmQgb25lIG9mIHRoZSBzeW1tZXRyeSBtYXBzIGJlbG93IGNhcnJpZXMgb25lIHN0YXRlIG9udG8gdGhlIG90aGVyIHdpdGggZXZlcnkKICAgICAgIGdhdWdlLWludmFyaWFudCBib25kIGFuZ2xlIHdpdGhpbiAxZS00IGRlZ3JlZXMuICBPdmVyIGEgbGlzdCwgY2xhc3NlcyBhcmUgdGhlIGNvbm5lY3RlZAogICAgICAgY29tcG9uZW50cyBvZiBTQU1FLgoKTUFQUyAgIEZvciBldmVyeSBncmFwaCBhdXRvbW9ycGhpc20gc2lnbWEgb2YgdGhlIDEyIHggMTIgdG9ydXMgKDE0NCB0cmFuc2xhdGlvbnMgeCB0aGUgOCBlbGVtZW50cyBvZgogICAgICAgdGhlIHNxdWFyZSdzIHBvaW50IGdyb3VwKSBhbmQgZXZlcnkgZXBzIGluIHsrMSwgLTF9OgogICAgICAgICAgIHBoaSdbc2lnbWEocyldID0gZXBzICogcGhpW3NdICsgY2hpW3NpZ21hKHMpXQogICAgICAgd2l0aCB0aGUgZ2F1Z2UgZml4IGNoaSBzb2x2ZWQgb24gYSBzcGFubmluZyB0cmVlIGZyb20sIGZvciBldmVyeSBib25kIGIgPSAoaSAtPiBqKSBhbmQgaXRzCiAgICAgICBpbWFnZSBiJyBqb2luaW5nIHNpZ21hKGkpLCBzaWdtYShqKSB3aXRoIG9yaWVudGF0aW9uIG8gPSArLTEsCiAgICAgICAgICAgY2hpW3NpZ21hIGpdIC0gY2hpW3NpZ21hIGldID0gbyAqIEEwW2InXSAtIGVwcyAqIEEwW2JdICAgICAgKG1vZCAyIHBpKQogICAgICAgYW5kIHRoZW4gY2hlY2tlZCBvbiBhbGwgMjg4IGJvbmRzLiAgVW5kZXIgYSBtYXAgdGhlIGdhdWdlLWludmFyaWFudCBib25kIGFuZ2xlcyBtb3ZlIGFzIGEKICAgICAgIHNpZ25lZCBwZXJtdXRhdGlvbiwgdGhldGEnW2InXSA9IG8gKiBlcHMgKiB0aGV0YVtiXS4gIEEgbWFwIHdob3NlIGZpeCBmYWlscyB0aGUgY2hlY2sgaXMKICAgICAgIHJlamVjdGVkLCBuZXZlciBrZXB0LgoKUnVuIGRpcmVjdGx5OiByZWJ1aWxkcyB0aGUgbWFwcyBhbmQgdGVzdHMgZXZlcnkga2VwdCBtYXAgb24gOCByYW5kb20gZmllbGRzIGluIHRoZSBwYXJrZWQgc2V0dGluZy4KIiIiCmltcG9ydCBudW1weSBhcyBucAppbXBvcnQgZHJhd2luZ19jYXJkX3YyIGFzIEQKCkwsIE5TLCBOQiA9IEQuTCwgRC5OUywgRC5OQgpBMCA9IEQuQTAKQVAsIFdQID0gRC5zZXR0aW5nKCdwYXJrZWQnKQpUT0xfRSwgVE9MX0RFRywgVE9MX0csIFRPTF9FViA9IDFlLTksIDFlLTQsIDFlLTksIDFlLTkKRDQgPSB7J2UnOiAoKDEsIDApLCAoMCwgMSkpLCAncjkwJzogKCgwLCAtMSksICgxLCAwKSksICdyMTgwJzogKCgtMSwgMCksICgwLCAtMSkpLCAncjI3MCc6ICgoMCwgMSksICgtMSwgMCkpLAogICAgICAnbXgnOiAoKC0xLCAwKSwgKDAsIDEpKSwgJ215JzogKCgxLCAwKSwgKDAsIC0xKSksICdtZCc6ICgoMCwgMSksICgxLCAwKSksICdtYSc6ICgoMCwgLTEpLCAoLTEsIDApKX0KX1hZID0gbnAuYXJyYXkoW1tzICUgTCwgcyAvLyBMXSBmb3IgcyBpbiByYW5nZShOUyldKQpfS0VZID0ge30KZm9yIF9iIGluIHJhbmdlKE5CKToKICAgIF9pLCBfaiA9IGludChELlRMW19iXSksIGludChELkhEW19iXSk7IF9LRVlbKG1pbihfaSwgX2opLCBtYXgoX2ksIF9qKSldID0gX2IKCgpkZWYgdGhldGEocGgpOgogICAgIiIiR2F1Z2UtaW52YXJpYW50IGJvbmQgYW5nbGVzLCB3cmFwcGVkIHRvIFstcGksIHBpKS4iIiIKICAgIHJldHVybiBELndyYXAoRC5yYXcocGgsIEEwKSkKCgpkZWYgYnVpbGQoTSwgdCwgZXBzKToKICAgICIiIk9uZSBtYXAsIG9yIE5vbmUgaWYgc2lnbWEgaXMgbm90IGEgZ3JhcGggYXV0b21vcnBoaXNtLiAgUmV0dXJucyBpdHMgc2l0ZSBtYXAsIGJvbmQgbWFwLAogICAgb3JpZW50YXRpb25zLCBzaWduLCBnYXVnZSBmaXggYW5kIHRoZSBsYXJnZXN0IGdhdWdlLWZpeCByZXNpZHVhbCBvdmVyIDI4OCBib25kcy4iIiIKICAgIHN4ID0gKF9YWSBAIG5wLmFycmF5KE0pLlQgKyBucC5hcnJheSh0KSkgJSBMCiAgICBzaWcgPSBzeFs6LCAwXSArIEwgKiBzeFs6LCAxXQogICAgaWYgbGVuKHNldChzaWcudG9saXN0KCkpKSAhPSBOUzoKICAgICAgICByZXR1cm4gTm9uZQogICAgYnAgPSBucC5lbXB0eShOQiwgaW50KTsgbyA9IG5wLmVtcHR5KE5CKQogICAgZm9yIGIgaW4gcmFuZ2UoTkIpOgogICAgICAgIGkyLCBqMiA9IGludChzaWdbRC5UTFtiXV0pLCBpbnQoc2lnW0QuSERbYl1dKQogICAgICAgIGsgPSBfS0VZLmdldCgobWluKGkyLCBqMiksIG1heChpMiwgajIpKSkKICAgICAgICBpZiBrIGlzIE5vbmU6CiAgICAgICAgICAgIHJldHVybiBOb25lCiAgICAgICAgYnBbYl0gPSBrOyBvW2JdID0gMS4wIGlmIChELlRMW2tdID09IGkyIGFuZCBELkhEW2tdID09IGoyKSBlbHNlIC0xLjAKICAgIHZhbCA9IG8gKiBBMFticF0gLSBlcHMgKiBBMAogICAgYWRqID0gW1tdIGZvciBfIGluIHJhbmdlKE5TKV0KICAgIGZvciBiIGluIHJhbmdlKE5CKToKICAgICAgICBpMiwgajIgPSBpbnQoc2lnW0QuVExbYl1dKSwgaW50KHNpZ1tELkhEW2JdXSkKICAgICAgICBhZGpbaTJdLmFwcGVuZCgoajIsIHZhbFtiXSkpOyBhZGpbajJdLmFwcGVuZCgoaTIsIC12YWxbYl0pKQogICAgY2hpID0gbnAuZnVsbChOUywgbnAubmFuKTsgY2hpWzBdID0gMC4wOyBzdGFjayA9IFswXQogICAgd2hpbGUgc3RhY2s6CiAgICAgICAgdSA9IHN0YWNrLnBvcCgpCiAgICAgICAgZm9yIHYsIGQgaW4gYWRqW3VdOgogICAgICAgICAgICBpZiBucC5pc25hbihjaGlbdl0pOgogICAgICAgICAgICAgICAgY2hpW3ZdID0gRC53cmFwKGNoaVt1XSArIGQpOyBzdGFjay5hcHBlbmQodikKICAgIHJlc2lkID0gZmxvYXQobnAuYWJzKEQud3JhcChjaGlbc2lnW0QuSERdXSAtIGNoaVtzaWdbRC5UTF1dIC0gdmFsKSkubWF4KCkpCiAgICByZXR1cm4gZGljdChzaWc9c2lnLCBicD1icCwgbz1vLCBlcHM9ZXBzLCBjaGk9Y2hpLCByZXNpZD1yZXNpZCkKCgpfQ0FDSEUgPSB7fQoKCmRlZiBtYXBzKCk6CiAgICAiIiJBbGwga2VwdCBtYXBzLCB0aGVpciBuYW1lcyAocG9pbnQtZ3JvdXAgZWxlbWVudCwgdHgsIHR5LCBlcHMpLCB0aGUgcmVqZWN0ZWQgbGlzdCwgYW5kIHRoZQogICAgc2lnbmVkLXBlcm11dGF0aW9uIHRhYmxlcyBQSU5WLCBTR04gd2l0aCB0aGV0YShpbWFnZSlbYiddID0gU0dOW2csIGInXSAqIHRoZXRhW1BJTlZbZywgYiddXS4iIiIKICAgIGlmIG5vdCBfQ0FDSEU6CiAgICAgICAga2VwdCwgbmFtZXMsIHJlamVjdGVkID0gW10sIFtdLCBbXQogICAgICAgIGZvciBubSwgTSBpbiBENC5pdGVtcygpOgogICAgICAgICAgICBmb3IgdHggaW4gcmFuZ2UoTCk6CiAgICAgICAgICAgICAgICBmb3IgdHkgaW4gcmFuZ2UoTCk6CiAgICAgICAgICAgICAgICAgICAgZm9yIGVwcyBpbiAoKzEsIC0xKToKICAgICAgICAgICAgICAgICAgICAgICAgZyA9IGJ1aWxkKE0sICh0eCwgdHkpLCBlcHMpCiAgICAgICAgICAgICAgICAgICAgICAgIGlmIGcgaXMgTm9uZSBvciBnWydyZXNpZCddID4gVE9MX0c6CiAgICAgICAgICAgICAgICAgICAgICAgICAgICByZWplY3RlZC5hcHBlbmQoKG5tLCB0eCwgdHksIGVwcykpOyBjb250aW51ZQogICAgICAgICAgICAgICAgICAgICAgICBrZXB0LmFwcGVuZChnKTsgbmFtZXMuYXBwZW5kKChubSwgdHgsIHR5LCBlcHMpKQogICAgICAgIFBJTlYgPSBucC5lbXB0eSgobGVuKGtlcHQpLCBOQiksIGludCk7IFNHTiA9IG5wLmVtcHR5KChsZW4oa2VwdCksIE5CKSkKICAgICAgICBmb3IgbiwgZyBpbiBlbnVtZXJhdGUoa2VwdCk6CiAgICAgICAgICAgIFBJTlZbbiwgZ1snYnAnXV0gPSBucC5hcmFuZ2UoTkIpOyBTR05bbiwgZ1snYnAnXV0gPSBnWydvJ10gKiBnWydlcHMnXQogICAgICAgIF9DQUNIRS51cGRhdGUoa2VwdD1rZXB0LCBuYW1lcz1uYW1lcywgcmVqZWN0ZWQ9cmVqZWN0ZWQsIFBJTlY9UElOViwgU0dOPVNHTikKICAgIHJldHVybiBfQ0FDSEUKCgpkZWYgYWN0KGcsIHBoKToKICAgICIiIlRoZSBpbWFnZSBvZiBhIHBoYXNlIGZpZWxkIHVuZGVyIG9uZSBrZXB0IG1hcC4iIiIKICAgIHEgPSBucC5lbXB0eShOUyk7IHFbZ1snc2lnJ11dID0gZ1snZXBzJ10gKiBwaCArIGdbJ2NoaSddW2dbJ3NpZyddXTsgcmV0dXJuIHEKCgpkZWYgYmVzdF9nYXAocCwgcSk6CiAgICAiIiJTbWFsbGVzdCwgb3ZlciBldmVyeSBrZXB0IG1hcCwgb2YgdGhlIGxhcmdlc3QgZ2F1Z2UtaW52YXJpYW50IGJvbmQtYW5nbGUgZ2FwIGluIGRlZ3JlZXMKICAgIGJldHdlZW4gdGhlIGltYWdlIG9mIHAgYW5kIHE7IGFuZCB0aGUgaW5kZXggb2YgYSBtYXAgYXR0YWluaW5nIGl0LiIiIgogICAgbSA9IG1hcHMoKTsgdHAsIHRxID0gdGhldGEocCksIHRoZXRhKHEpCiAgICBnYXBzID0gbnAuZGVncmVlcyhucC5hYnMoRC53cmFwKG1bJ1NHTiddICogdHBbbVsnUElOViddXSAtIHRxKSkubWF4KGF4aXM9MSkpCiAgICBrID0gaW50KG5wLmFyZ21pbihnYXBzKSk7IHJldHVybiBmbG9hdChnYXBzW2tdKSwgawoKCmRlZiBzYW1lKHAsIHEpOgogICAgaWYgYWJzKEQuZW5lcmd5KHAsIEFQLCBXUCkgLSBELmVuZXJneShxLCBBUCwgV1ApKSA+PSBUT0xfRToKICAgICAgICByZXR1cm4gRmFsc2UKICAgIHJldHVybiBiZXN0X2dhcChwLCBxKVswXSA8IFRPTF9ERUcKCgpkZWYgcmVzdF9yZWFkaW5nKHBoKToKICAgICIiIlRoZSBSRVNUIHRlc3QgYW5kIHRoZSByZWFkaW5ncyBpdCBpcyBtYWRlIGZyb20uICBOb3RoaW5nIGlzIG1vdmVkLiIiIgogICAgZyA9IEQuZ3JhZChwaCwgQVAsIFdQKTsgZXYgPSBucC5saW5hbGcuZWlndmFsc2goRC5oZXNzKHBoLCBBUCwgV1ApKQogICAgciA9IGRpY3QoRT1ELmVuZXJneShwaCwgQVAsIFdQKSwgRTEyPSclLjEyZicgJSBELmVuZXJneShwaCwgQVAsIFdQKSwKICAgICAgICAgICAgIGdfb2ZmX3NpdGUwPWZsb2F0KG5wLmFicyhnWzE6XSkubWF4KCkpLCBnX3NpdGUwPWZsb2F0KGdbMF0pLAogICAgICAgICAgICAgaW5kZXg9aW50KChldiA8IC1UT0xfRVYpLnN1bSgpKSwgemVybz1pbnQoKG5wLmFicyhldikgPD0gVE9MX0VWKS5zdW0oKSksCiAgICAgICAgICAgICBsYW1iZGFfMT1mbG9hdChldltldiA+IFRPTF9FVl1bMF0pIGlmIChldiA+IFRPTF9FVikuYW55KCkgZWxzZSBOb25lKQogICAgclsncmVzdCddID0gYm9vbChyWydnX29mZl9zaXRlMCddIDwgVE9MX0cgYW5kIHJbJ2luZGV4J10gPT0gMCBhbmQgclsnemVybyddID09IDEpCiAgICByZXR1cm4gcgoKCmRlZiBpc19yZXN0KHBoKToKICAgIHJldHVybiByZXN0X3JlYWRpbmcocGgpWydyZXN0J10KCgpkZWYgY2xhc3NlcyhzdGF0ZXMpOgogICAgIiIiQ29ubmVjdGVkIGNvbXBvbmVudHMgb2YgU0FNRSBvdmVyIGEgbGlzdCBvZiBwaGFzZSBmaWVsZHMuICBSZXR1cm5zIGxpc3RzIG9mIGxpc3QgaW5kaWNlcy4iIiIKICAgIEUgPSBbRC5lbmVyZ3kocywgQVAsIFdQKSBmb3IgcyBpbiBzdGF0ZXNdOyBwYXIgPSBsaXN0KHJhbmdlKGxlbihzdGF0ZXMpKSkKICAgIGRlZiByb290KGspOgogICAgICAgIHdoaWxlIHBhcltrXSAhPSBrOgogICAgICAgICAgICBwYXJba10gPSBwYXJbcGFyW2tdXTsgayA9IHBhcltrXQogICAgICAgIHJldHVybiBrCiAgICBmb3IgYSBpbiByYW5nZShsZW4oc3RhdGVzKSk6CiAgICAgICAgZm9yIGIgaW4gcmFuZ2UoYSArIDEsIGxlbihzdGF0ZXMpKToKICAgICAgICAgICAgaWYgcm9vdChhKSA9PSByb290KGIpIG9yIGFicyhFW2FdIC0gRVtiXSkgPj0gVE9MX0U6CiAgICAgICAgICAgICAgICBjb250aW51ZQogICAgICAgICAgICBpZiBiZXN0X2dhcChzdGF0ZXNbYV0sIHN0YXRlc1tiXSlbMF0gPCBUT0xfREVHOgogICAgICAgICAgICAgICAgcGFyW3Jvb3QoYildID0gcm9vdChhKQogICAgb3V0ID0ge30KICAgIGZvciBrIGluIHJhbmdlKGxlbihzdGF0ZXMpKToKICAgICAgICBvdXQuc2V0ZGVmYXVsdChyb290KGspLCBbXSkuYXBwZW5kKGspCiAgICByZXR1cm4gbGlzdChvdXQudmFsdWVzKCkpCgoKaWYgX19uYW1lX18gPT0gJ19fbWFpbl9fJzoKICAgIGltcG9ydCBqc29uCiAgICBtID0gbWFwcygpOyBybmcgPSBucC5yYW5kb20uZGVmYXVsdF9ybmcoMjAyNjEwMDUpCiAgICBGID0gW3JuZy51bmlmb3JtKC1ucC5waSwgbnAucGksIE5TKSBmb3IgXyBpbiByYW5nZSg4KV0KICAgIHdFID0gd1QgPSAwLjAKICAgIGZvciBnIGluIG1bJ2tlcHQnXToKICAgICAgICBmb3IgZiBpbiBGOgogICAgICAgICAgICBxID0gYWN0KGcsIGYpCiAgICAgICAgICAgIHdFID0gbWF4KHdFLCBhYnMoRC5lbmVyZ3kocSwgQVAsIFdQKSAtIEQuZW5lcmd5KGYsIEFQLCBXUCkpKQogICAgICAgICAgICB0ZiA9IHRoZXRhKGYpOyB0aSA9IG5wLmVtcHR5KE5CKTsgdGlbZ1snYnAnXV0gPSBnWydvJ10gKiBnWydlcHMnXSAqIHRmCiAgICAgICAgICAgIHdUID0gbWF4KHdULCBmbG9hdChucC5hYnMoRC53cmFwKHRoZXRhKHEpIC0gdGkpKS5tYXgoKSkpCiAgICBwcmludChqc29uLmR1bXBzKHsnbWFwcyBrZXB0LCBvZiAxMTUyIHNpdGUgbWFwcyB4IDIgc2lnbnMnOiBsZW4obVsna2VwdCddKSwKICAgICAgICAgICAgICAgICAgICAgICdtYXBzIHJlamVjdGVkJzogbGVuKG1bJ3JlamVjdGVkJ10pLAogICAgICAgICAgICAgICAgICAgICAgJ2xhcmdlc3QgZ2F1Z2UtZml4IHJlc2lkdWFsIG92ZXIgMjg4IGJvbmRzLCByYWQnOiBtYXgoZ1sncmVzaWQnXSBmb3IgZyBpbiBtWydrZXB0J10pLAogICAgICAgICAgICAgICAgICAgICAgJ2xhcmdlc3QgfGRFfCBvdmVyIDggcmFuZG9tIGZpZWxkcywgcGFya2VkIHNldHRpbmcnOiB3RSwKICAgICAgICAgICAgICAgICAgICAgICdsYXJnZXN0IHx0aGV0YShpbWFnZSkgLSBzaWduZWQgcGVybXV0YXRpb258LCByYWQnOiB3VCwKICAgICAgICAgICAgICAgICAgICAgICdldmVyeSBrZXB0IG1hcCBleGFjdCB0byAxZS05IGluIEUnOiBib29sKHdFIDwgVE9MX0UpfSwgaW5kZW50PTEpKQo='
RELAX_B64 = 'ZGVmIHJlbGF4KHBoLCBhbGxvd2VkX3dpbmQpOgogICAgIiIiT05FIGNyb3NzaW5nIGVxdWFsIHRvIGFsbG93ZWRfd2luZCBpcyBhY2NlcHRlZCB0aGUgZmlyc3QgdGltZSBpdCBpcyBvZmZlcmVkOyBldmVyeSBvdGhlcgogICAgY2hhbmdlIG9mIGNoaSBpcyByZWZ1c2VkLCBiZWZvcmUgYW5kIGFmdGVyLiAgV2hldGhlciBpdCBpcyB1c2VkIGlzIHJldHVybmVkLCBub3QgcmVxdWlyZWQuIiIiCiAgICBwaCA9IHBoLmNvcHkoKTsgYzAgPSBELmNoaShwaCwgQSk7IGFsID0gMC4wMjU7IGFjYyA9IHJlZiA9IDA7IHVzZWQgPSBGYWxzZQogICAgZm9yIF8gaW4gcmFuZ2UoNDAwMDAwMCk6CiAgICAgICAgZyA9IEQuZ3JhZChwaCwgQSwgVyk7IGdbMF0gPSAwLjAKICAgICAgICBpZiBucC5hYnMoZykubWF4KCkgPCAxZS05OiByZXR1cm4gcGgsIGFjYywgcmVmLCBUcnVlLCB1c2VkCiAgICAgICAgcSA9IHBoIC0gYWwgKiBnCiAgICAgICAgY3EgPSBELmNoaShxLCBBKQogICAgICAgIGlmIG5vdCBucC5hcnJheV9lcXVhbChjcSwgYzApOgogICAgICAgICAgICBpZiAobm90IHVzZWQpIGFuZCBucC5hcnJheV9lcXVhbChjcSAtIGMwLCBhbGxvd2VkX3dpbmQpOgogICAgICAgICAgICAgICAgdXNlZCA9IFRydWU7IGMwID0gY3E7IHBoID0gcTsgYWNjICs9IDE7IGFsID0gMC4wMjU7IGNvbnRpbnVlCiAgICAgICAgICAgIHJlZiArPSAxOyBhbCAqPSAwLjUKICAgICAgICAgICAgaWYgYWwgPCAxZS0xMjogcmV0dXJuIHBoLCBhY2MsIHJlZiwgRmFsc2UsIHVzZWQKICAgICAgICAgICAgY29udGludWUKICAgICAgICBwaCA9IHE7IGFjYyArPSAxOyBhbCA9IDAuMDI1CiAgICByZXR1cm4gcGgsIGFjYywgcmVmLCBGYWxzZSwgdXNlZAo='

def sha(b):
    return hashlib.sha256(b).hexdigest()

def main():
    t_run = time.time()
    logf = open(LOG, 'w', encoding='utf-8', newline='\n', buffering=1)
    def log(msg):
        logf.write(msg + '\n')
        logf.flush()
    here = open(os.path.abspath(__file__), 'rb').read()
    script_hash = sha(here)
    print('HASH ' + script_hash, flush=True)
    log('HASH ' + script_hash)
    log('numpy ' + np.__version__)
    log('python ' + sys.version.replace('\n', ' '))
    pred = open(PRED, 'rb').read()
    seal = open(SEAL, 'rb').read()
    if sha(pred) != PRED_HASH or seal != (PRED_HASH + '\n').encode('ascii') or b'\r' in seal:
        log('seal mismatch')
        print('LETTER0_STOP', flush=True)
        print('FAILED', flush=True)
        return
    card_src = base64.b64decode(CARD_B64)
    same_src = base64.b64decode(SAME_B64)
    relax_src = base64.b64decode(RELAX_B64)
    files = {
        'drawing_card_v2.py': os.path.join(DL, 'drawing_card_v2.py'),
        'SAME.py': os.path.join(DL, 'SAME.py'),
        'GROUND_chiralA_H05.npy': os.path.join(DL, 'GROUND_chiralA_H05.npy'),
        'PARKED_2x2.npy': os.path.join(DL, 'PARKED_2x2.npy'),
        'PARKED_3x2_t060.npy': os.path.join(DL, 'PARKED_3x2_t060.npy'),
        'OUTCOME_park_P3.md': os.path.join(DL, 'OUTCOME_park_P3.md'),
        'NOTE_wire.md': os.path.join(DL, 'NOTE_wire.md'),
        'OUTCOME_erase16.md': os.path.join(DL, 'OUTCOME_erase16.md'),
        'WIRE_SYM.out': os.path.join(DL, 'WIRE_SYM.out'),
    }
    file_hash = {}
    for name, path in files.items():
        file_hash[name] = sha(open(path, 'rb').read())
        log('file %s %s' % (name, file_hash[name]))
    if file_hash['drawing_card_v2.py'] != sha(card_src) or file_hash['SAME.py'] != sha(same_src):
        log('copied block does not match the file')
        print('LETTER0_STOP', flush=True)
        print('FAILED', flush=True)
        return
    tar_path = os.path.join(DL, 'PARKED_B2_code.tar.gz')
    with tarfile.open(tar_path, 'r:gz') as tf:
        raw_b2 = tf.extractfile('run_parkedB2.py').read()
    file_hash['run_parkedB2.py'] = sha(raw_b2)
    log('file run_parkedB2.py %s' % file_hash['run_parkedB2.py'])
    b2_lines = raw_b2.decode('utf-8').splitlines()
    relax_disk = ('\n'.join(b2_lines[154:171]) + '\n').encode('utf-8')
    if relax_disk != relax_src:
        log('relax lines 155-171 do not match the copy')
        print('LETTER0_STOP', flush=True)
        print('FAILED', flush=True)
        return
    log('copied drawing_card_v2.py lines 1-%d sha %s' % (card_src.count(b'\n'), file_hash['drawing_card_v2.py']))
    log('copied SAME.py lines 1-%d sha %s' % (same_src.count(b'\n'), file_hash['SAME.py']))
    log('copied run_parkedB2.py lines 155-171 sha %s' % file_hash['run_parkedB2.py'])
    log('relax deletions: site-0 freeze, single allowed wind, refusal of chi changes, step-halving')
    mod = types.ModuleType('drawing_card_v2')
    mod.__file__ = '<copied drawing_card_v2.py>'
    mod.__name__ = 'drawing_card_v2'
    sys.modules['drawing_card_v2'] = mod
    exec(compile(card_src, '<copied drawing_card_v2.py>', 'exec'), mod.__dict__)
    same_ns = {'__name__': 'SAME', '__file__': '<copied SAME.py>'}
    exec(compile(same_src, '<copied SAME.py>', 'exec'), same_ns)
    D = mod
    act = same_ns['act']
    maps = same_ns['maps']
    log('stdlib numpy %s hashlib from python %s' % (np.__version__, sys.version.split()[0]))
    res = D.selftest(DL)
    npass = sum(1 for _, r in res if r == 'PASS')
    nfail = sum(1 for _, r in res if r == 'FAIL')
    nskip = sum(1 for _, r in res if r == 'SKIP')
    log('self-test %d PASS, %d FAIL, %d SKIPPED' % (npass, nfail, nskip))
    for n, r in res:
        if r != 'PASS':
            log('self-test %s %s' % (r, n))
    m = maps()
    log('maps kept %d rejected %d' % (len(m['kept']), len(m['rejected'])))
    ground = np.load(files['GROUND_chiralA_H05.npy'])
    X0 = np.load(files['PARKED_2x2.npy'])
    P3 = np.load(files['PARKED_3x2_t060.npy'])
    for label, arr in (('ground', ground), ('X0', X0), ('P3', P3)):
        buf = D.buffer_hash(arr)
        log('buffer %s %s' % (label, buf))
        file_hash['buffer ' + label] = buf
    D.chiA(files['GROUND_chiralA_H05.npy'])
    names = m['names']
    kept = m['kept']
    def find_map(key):
        hits = [i for i, nm in enumerate(names) if nm == key]
        return hits
    s_hits = find_map(('e', 11, 0, -1))
    c_hits = find_map(('e', 0, 0, -1))
    log('S hits %s C hits %s' % (len(s_hits), len(c_hits)))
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
    checks = []
    def check(name, ok):
        checks.append((name, bool(ok)))
        log('check %s %s' % (name, 'HOLD' if ok else 'MISS'))
    check('self-test', nfail == 0 and nskip == 0)
    check('maps', len(m['kept']) == 2304 and len(m['rejected']) == 0)
    check('S map', len(s_hits) == 1)
    check('C map', len(c_hits) == 1)
    check('Q map', len(q_hits) == 1)
    A0 = D.A0
    check('A0 horizontal', float(A0[16]) == 0.0 and float(A0[20]) == 0.0 and float(A0[18]) == 0.0)
    def phase_setting(name):
        A = A0.copy()
        w = np.ones(D.NB)
        if name == 'open16':
            A[16] = -0.60
            w[16] = 0.0
        elif name == 'close16':
            A[16] = -0.60
        elif name == 'open20':
            A[20] = -0.60
            w[20] = 0.0
        elif name == 'close20':
            A[20] = -0.60
        elif name != 'parked':
            raise ValueError(name)
        return A, w
    for card_name, phase_name in (('parked', 'parked'), ('open_gate', 'open16'), ('close', 'close16')):
        Ac, wc = D.setting(card_name)
        Ap, wp = phase_setting(phase_name)
        check('setting ' + phase_name, np.array_equal(Ac, Ap) and np.array_equal(wc, wp))
    if not (len(s_hits) == 1 and len(c_hits) == 1 and len(q_hits) == 1):
        write_outcome(script_hash, file_hash, checks, None, log)
        print('LETTER0_STOP', flush=True)
        print('FAILED', flush=True)
        return
    S = kept[s_hits[0]]
    Cmap = kept[c_hits[0]]
    Q = kept[q_hits[0]]
    SX = act(S, X0)
    CG = act(Cmap, ground)
    CX = act(Cmap, X0)
    CP = act(Cmap, P3)
    Ap, wp = phase_setting('parked')
    loaded = {
        'ground': ground, 'X0': X0, 'S(X0)': SX, 'P3': P3,
        'C(ground)': CG, 'C(X0)': CX, 'C(P3)': CP,
    }
    loaded_read = {}
    for name, ph in loaded.items():
        loaded_read[name] = read_state(D, ph, Ap, wp)
        r = loaded_read[name]
        log('loaded %s E %.12f set %s index %d zero %d g_off %.3e g_all %.3e g0 %.3e lam %s' % (
            name, r['E'], r['dset'], r['index'], r['zero'], r['g_off'], r['g_all'], r['g0'], fmt_lam(r['lam'])))
    ES = loaded_read['S(X0)']['E']
    check('S energy', abs(ES - (-200.455783854094)) < 1e-9)
    check('S set', loaded_read['S(X0)']['dset'] == [8, 9, 140, 141])
    check('X0 energy', abs(loaded_read['X0']['E'] - ES) < 1e-9)
    check('P3 energy', abs(loaded_read['P3']['E'] - (-199.673205267194)) < 1e-9)
    for name in loaded:
        r = loaded_read[name]
        check(name + ' index', r['index'] == 0 and r['zero'] == 1 and r['g_off'] < 1e-9)
    for src, img in (('ground', 'C(ground)'), ('X0', 'C(X0)'), ('P3', 'C(P3)')):
        a = loaded_read[src]
        b = loaded_read[img]
        check(img + ' energy', abs(a['E'] - b['E']) < 1e-9)
        check(img + ' chi', np.array_equal(b['chi'], -a['chi']))
    letter0 = all(ok for _, ok in checks)
    if not letter0:
        write_outcome(script_hash, file_hash, checks, None, log)
        print('LETTER0_STOP', flush=True)
        print('FAILED', flush=True)
        return
    log('LETTER0 readings HOLD, settling')
    print('LETTER0 HOLD', flush=True)
    settled = {}
    settle_rec = {}
    for name, ph in loaded.items():
        log('SETTLE %s' % name)
        rec, ph2, stop = run_relax_maybe_nudge(D, ph, Ap, wp, log, name, 0, 'settle')
        settle_rec[name] = rec
        settled[name] = ph2
        append_phase(name, 0, rec)
        if stop or (not rec['converged']) or rec['chi_fail'] or rec['crossings'] or not same_chi(loaded_read[name], rec):
            log('settle did not keep %s' % name)
            bundle = pack(script_hash, file_hash, checks, settled, settle_rec, {}, {}, {}, letter0_ran=True)
            bundle['settle_stop'] = name
            write_outcome_bundle(bundle)
            print('LETTER0_STOP', flush=True)
            print('FAILED', flush=True)
            return
        log('settled %s E %.12f set %s index %d zero %d steps %d' % (
            name, rec['E'], rec['dset'], rec['index'], rec['zero'], rec['steps']))
    q_x = read_state(D, act(Q, settled['X0']), Ap, wp)
    log('Q(settled X0) vs settled S(X0) %s' % ('same' if same_rest(q_x, settle_rec['S(X0)']) else 'different'))
    cycles = ['open16', 'close16', 'parked', 'open20', 'close20', 'parked']
    swap = ['open20', 'close20', 'parked', 'open16', 'close16', 'parked']
    runs = {}
    for name in ('ground', 'X0', 'S(X0)', 'P3'):
        log('RUN %s' % name)
        runs[name] = run_cycles(D, settled[name], cycles, 3, log, name, phase_setting)
    tag_runs(settle_rec, runs)
    letter1 = score_letter1(runs)
    letter2 = score_letter2(runs, settle_rec)
    log('letter1 %s letter2 %s' % (letter1['pass'], letter2['pass']))
    swap_run = None
    letter3 = {'pass': False, 'ran': False, 'notes': []}
    if letter1['pass'] and letter2['pass']:
        log('RUN S(X0) swap')
        swap_run = run_cycles(D, settled['S(X0)'], swap, 3, log, 'S(X0)-swap', phase_setting)
        tag_runs(settle_rec, runs, swap_run)
        letter3 = score_letter3(D, act, Q, runs['X0'], swap_run, phase_setting)
        letter3['ran'] = True
        log('letter3 %s' % letter3['pass'])
    else:
        letter3['notes'].append('not run: a previous letter did not read as named')
        log('letter3 not run')
    c_runs = {}
    for name in ('C(ground)', 'C(X0)', 'C(P3)'):
        log('RUN %s' % name)
        c_runs[name] = run_cycles(D, settled[name], cycles, 3, log, name, phase_setting)
    tag_runs(settle_rec, runs, swap_run, c_runs)
    bundle = pack(script_hash, file_hash, checks, settled, settle_rec, runs, swap_run, c_runs, True)
    bundle['letter1'] = letter1
    bundle['letter2'] = letter2
    bundle['letter3'] = letter3
    bundle['seconds'] = time.time() - t_run
    write_outcome_bundle(bundle)
    passed = letter1['pass'] and letter2['pass'] and letter3['pass']
    log('seconds %.1f pass %s' % (bundle['seconds'], passed))
    print('DONE' if passed else 'FAILED', flush=True)

def fmt_lam(x):
    return 'none' if x is None else '%.6e' % x

def read_state(D, ph, A, w):
    g = D.grad(ph, A, w)
    ev = np.linalg.eigvalsh(D.hess(ph, A, w))
    tol = 1e-9
    index = int((ev < -tol).sum())
    zero = int((np.abs(ev) <= tol).sum())
    others = ev[np.abs(ev) > tol]
    lam = float(others[0]) if others.size else None
    return {
        'E': D.energy(ph, A, w),
        'chi': D.chi(ph, A),
        'dset': D.dset(ph, A),
        'g_off': float(np.abs(g[1:]).max()),
        'g_all': float(np.abs(g).max()),
        'g0': float(g[0]),
        'index': index,
        'zero': zero,
        'lam': lam,
    }

def same_chi(a, b):
    return np.array_equal(a['chi'], b['chi'])

def same_rest(a, b):
    return np.array_equal(a['chi'], b['chi']) and abs(a['E'] - b['E']) < 1e-9

def relax(D, ph, A, W):
    """run_parkedB2.py lines 155-171 with the site-0 freeze, the single allowed wind,
    the refusal of chi changes and the step-halving deleted. Chi changes are logged."""
    ph = ph.copy()
    c0 = D.chi(ph, A)
    al = 0.025
    acc = 0
    events = []
    max_raw = 0.0
    max_dw = 0.0
    for _ in range(4000000):
        g = D.grad(ph, A, W)
        if np.abs(g).max() < 1e-9:
            return ph, acc, True, events, max_raw, max_dw
        raw0 = D.raw(ph, A)
        w0 = D.wrap(raw0)
        q = ph - al * g
        raw1 = D.raw(q, A)
        draw = np.abs(raw1 - raw0)
        step_raw = float(draw.max())
        if step_raw > max_raw:
            max_raw = step_raw
        w1 = D.wrap(raw1)
        dw = w1 - w0
        step_dw = float(np.abs(dw).max())
        if step_dw > max_dw:
            max_dw = step_dw
        cq = D.chi(q, A)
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
    free = np.arange(1, D.NS)
    H = D.hess(ph, A, w)
    Hr = H[np.ix_(free, free)]
    ev, V = np.linalg.eigh(Hr)
    v = np.zeros(D.NS)
    v[free] = V[:, 0]
    nrm = float(np.linalg.norm(v))
    v /= nrm
    return v, float(ev[0]), nrm

def run_relax_maybe_nudge(D, ph, A, w, log, start, cycle, phase):
    ph2, steps, ok, events, max_raw, max_dw = relax(D, ph, A, w)
    crossings, chi_fail, thr, cut_ok = classify(D, events, max_raw)
    rec = read_state(D, ph2, A, w)
    rec.update({
        'phase': phase, 'steps': steps, 'converged': ok, 'crossings': crossings,
        'chi_fail': chi_fail or (not cut_ok), 'max_raw': max_raw, 'max_dw': max_dw,
        'thr': thr, 'cut_ok': cut_ok, 'nudged': False, 'nudge_stop': False, 'ph': ph2,
    })
    log('phase %s c%d %s steps %d conv %d E %.12f set %s idx %d zero %d cross %d raw %.3e dw %.3e' % (
        start, cycle, phase, steps, int(ok), rec['E'], rec['dset'], rec['index'], rec['zero'],
        len(crossings), max_raw, max_dw))
    if not ok:
        return rec, ph2, True
    if rec['index'] >= 1 or rec['zero'] >= 2:
        v, ev0, nrm = nudge_vector(D, ph2, A, w)
        land = []
        phs = []
        for sign in (+1.0, -1.0):
            phn, sn, okn, evn, mr, md = relax(D, ph2 + sign * 0.05 * v, A, w)
            cr, cf, thrn, cutn = classify(D, evn, mr)
            rn = read_state(D, phn, A, w)
            rn.update({
                'phase': phase + ' nudge %+.2f' % (sign * 0.05), 'steps': sn, 'converged': okn,
                'crossings': cr, 'chi_fail': cf or (not cutn), 'max_raw': mr, 'max_dw': md,
                'thr': thrn, 'cut_ok': cutn, 'nudged': True, 'nudge_stop': False, 'ph': phn,
                'sign': sign,
            })
            land.append(rn)
            phs.append(phn)
            log('nudge %s c%d %s sign %+.2f steps %d conv %d E %.12f set %s idx %d' % (
                start, cycle, phase, sign, sn, int(okn), rn['E'], rn['dset'], rn['index']))
        rec['nudged'] = True
        rec['nudge_lands'] = land
        both_rest = all(r['converged'] and r['index'] == 0 and r['zero'] == 1 and r['g_all'] < 1e-9 for r in land)
        if both_rest and same_rest(land[0], land[1]):
            kept = land[0]
            kept['phase'] = phase
            kept['nudged'] = True
            kept['nudge_stop'] = False
            kept['nudge_lands'] = land
            kept['crossings'] = crossings + kept['crossings']
            kept['chi_fail'] = chi_fail or (not cut_ok) or land[0]['chi_fail'] or land[1]['chi_fail']
            kept['steps'] = steps + land[0]['steps']
            return kept, phs[0], False
        rec['nudge_stop'] = True
        return rec, ph2, True
    return rec, ph2, False

def run_cycles(D, ph, phases, ncycles, log, start, phase_setting):
    out = []
    stopped = False
    for c in range(1, ncycles + 1):
        crec = []
        for phase in phases:
            if stopped:
                break
            A, w = phase_setting(phase)
            rec, ph, stop = run_relax_maybe_nudge(D, ph, A, w, log, start, c, phase)
            crec.append(rec)
            append_phase(start, c, rec)
            if stop or (not rec['converged']):
                stopped = True
        out.append(crec)
        if stopped:
            break
    return {'phases': out, 'stopped': stopped, 'ph': ph}

def append_phase(start, cycle, rec):
    row = {
        'start': start, 'cycle': cycle, 'phase': rec['phase'], 'steps': rec['steps'],
        'converged': rec['converged'], 'E': rec['E'], 'dset': rec['dset'],
        'index': rec['index'], 'zero': rec['zero'], 'lam': rec['lam'],
        'crossings': [(c.get('bond'), c.get('k'), c.get('fail')) for c in rec['crossings']],
        'chi_fail': rec['chi_fail'], 'nudge_stop': rec['nudge_stop'],
    }
    with open(PHASES, 'a', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(row) + '\n')

def cross_names(rec):
    return [(c['bond'], c['k']) for c in rec['crossings'] if not c.get('fail')]

def score_letter1(runs):
    notes = []
    ok = True
    expect = {
        'ground': ('ground', 'ground', []),
        'X0': ('P3', 'P3', [(16, +1)]),
        'S(X0)': ('S(X0)', 'P3', [(20, +1)]),
        'P3': ('P3', 'P3', []),
    }
    # The half and the end are parked rests. Their names are matched by the caller
    # through chi and E against the settled catalog, stored on each parked rec later.
    for name, (half_name, end_name, want) in expect.items():
        run = runs[name]
        if run['stopped'] or len(run['phases']) < 1 or len(run['phases'][0]) < 6:
            ok = False
            notes.append('%s did not finish cycle 1' % name)
            continue
        c1 = run['phases'][0]
        got = []
        where = []
        for rec in c1:
            for bond, k in cross_names(rec):
                got.append((bond, k))
                where.append(rec['phase'])
        if got != want:
            ok = False
            notes.append('%s cycle 1 crossings %s in %s' % (name, got, where))
        if want and where != ['open16' if want[0][0] == 16 else 'open20']:
            ok = False
            notes.append('%s crossing phase %s' % (name, where))
        if run['phases'][0][2].get('who') != half_name:
            ok = False
            notes.append('%s half %s' % (name, run['phases'][0][2].get('who')))
        if run['phases'][0][5].get('who') != end_name:
            ok = False
            notes.append('%s end %s' % (name, run['phases'][0][5].get('who')))
        for c in run['phases'][1:]:
            extra = [cross_names(rec) for rec in c if cross_names(rec) or rec['chi_fail']]
            if extra or len(c) < 6:
                ok = False
                notes.append('%s later cycle crossings %s' % (name, extra))
    return {'pass': ok, 'notes': notes}

def score_letter2(runs, settle_rec):
    notes = []
    ok = True
    for name in ('ground', 'X0', 'S(X0)', 'P3'):
        s = settle_rec[name]
        if (not s['converged']) or s['chi_fail'] or s['nudge_stop'] or s['crossings']:
            ok = False
            notes.append('settle %s' % name)
        run = runs[name]
        if run['stopped']:
            ok = False
            notes.append('stopped %s' % name)
        for c in run['phases']:
            for rec in c:
                if (not rec['converged']) or rec['chi_fail'] or rec['nudge_stop']:
                    ok = False
                    notes.append('relax %s %s' % (name, rec['phase']))
    for recs in runs['P3']['phases']:
        for rec in recs:
            if cross_names(rec):
                ok = False
                notes.append('P3 crossed %s' % rec['phase'])
    for bond, k in all_cross(runs['X0']):
        if bond in (18, 20):
            ok = False
            notes.append('X0 core %d' % bond)
    for bond, k in all_cross(runs['S(X0)']):
        if bond in (16, 18):
            ok = False
            notes.append('S(X0) core %d' % bond)
    x0 = all_cross(runs['X0'])
    sx = all_cross(runs['S(X0)'])
    if len(x0) != 1 or len(sx) != 1:
        ok = False
        notes.append('restore counts %d %d' % (len(x0), len(sx)))
    return {'pass': ok, 'notes': notes}

def all_cross(run):
    out = []
    for c in run['phases']:
        for rec in c:
            out.extend(cross_names(rec))
    return out

def score_letter3(D, act, Q, x0_run, swap_run, phase_setting):
    notes = []
    ok = True
    if swap_run['stopped'] or len(swap_run['phases']) != len(x0_run['phases']):
        return {'pass': False, 'ran': True, 'notes': ['swap did not finish the same cycles']}
    bp = Q['bp']
    for ci, (cx, cs) in enumerate(zip(x0_run['phases'], swap_run['phases'])):
        if len(cx) != len(cs):
            ok = False
            notes.append('cycle %d length' % (ci + 1))
            continue
        for recx, recs in zip(cx, cs):
            A, w = phase_setting(recs['phase'])
            qp = act(Q, recx['ph'])
            rq = read_state(D, qp, A, w)
            if not same_rest(rq, recs):
                ok = False
                notes.append('rest cycle %d %s' % (ci + 1, recs['phase']))
            ix = [c for c in recx['crossings'] if not c.get('fail')]
            iz = [c for c in recs['crossings'] if not c.get('fail')]
            if len(ix) != len(iz) or recx['chi_fail'] or recs['chi_fail']:
                ok = False
                notes.append('crossing count cycle %d %s' % (ci + 1, recs['phase']))
                continue
            for a, b in zip(ix, iz):
                image_bond = int(bp[a['bond']])
                pre = act(Q, a['pre'])
                post = act(Q, a['post'])
                dchi = D.chi(post, A) - D.chi(pre, A)
                got = D.wind(b['bond'], b['k'])
                if image_bond != b['bond'] or not np.array_equal(dchi, got):
                    ok = False
                    notes.append('crossing image %d -> %d vs %d' % (a['bond'], image_bond, b['bond']))
    return {'pass': ok, 'ran': True, 'notes': notes}

def pack(script_hash, file_hash, checks, settled, settle_rec, runs, swap_run, c_runs, letter0_ran):
    return {
        'script_hash': script_hash, 'file_hash': file_hash, 'checks': checks,
        'settle_rec': settle_rec, 'runs': runs, 'swap_run': swap_run,
        'c_runs': c_runs, 'letter0_ran': letter0_ran,
    }

def tag_runs(settle_rec, runs, swap_run=None, c_runs=None):
    catalog = dict(settle_rec)
    def tag(rec):
        if rec.get('phase') not in ('parked', 'settle'):
            return
        hits = [name for name, ref in catalog.items() if same_rest(ref, rec)]
        rec['who'] = hits[0] if len(hits) == 1 else ('/'.join(hits) if hits else 'unnamed')
    for rec in settle_rec.values():
        tag(rec)
    for run in list(runs.values()) + list((c_runs or {}).values()):
        for c in run['phases']:
            for rec in c:
                tag(rec)
    if swap_run:
        for c in swap_run['phases']:
            for rec in c:
                tag(rec)

def who_against(catalog, rec):
    hits = [name for name, ref in catalog.items() if same_rest(ref, rec)]
    return hits

def write_outcome(script_hash, file_hash, checks, extra, log):
    bundle = {
        'script_hash': script_hash, 'file_hash': file_hash, 'checks': checks,
        'settle_rec': {}, 'runs': {}, 'swap_run': None, 'c_runs': {},
        'letter0_ran': False, 'letter1': {'pass': False, 'notes': ['not run']},
        'letter2': {'pass': False, 'notes': ['not run']},
        'letter3': {'pass': False, 'ran': False, 'notes': ['not run']},
        'seconds': 0.0,
    }
    write_outcome_bundle(bundle)

def phase_line(rec):
    labels = []
    for c in rec['crossings']:
        if c.get('fail'):
            labels.append('unlabelled')
        else:
            labels.append('wind(%d,%+d)' % (c['bond'], c['k']))
    gross = {}
    for lab in labels:
        gross[lab] = gross.get(lab, 0) + 1
    if not gross:
        cross = 'none'
    else:
        cross = ', '.join('%s x%d' % (k, v) for k, v in gross.items())
    who = rec.get('who')
    who_s = '' if not who else ' name %s' % who
    return 'E %.12f set %s index %d zero %d lam %s steps %d conv %d cross %s%s' % (
        rec['E'], rec['dset'], rec['index'], rec['zero'], fmt_lam(rec['lam']),
        rec['steps'], int(rec['converged']), cross, who_s)

def write_outcome_bundle(bundle):
    catalog = {}
    for name, rec in bundle['settle_rec'].items():
        catalog[name] = rec
    def tag(rec):
        if rec is None:
            return
        hits = who_against(catalog, rec)
        rec['who'] = hits[0] if len(hits) == 1 else ('/' .join(hits) if hits else 'unnamed')
    for rec in bundle['settle_rec'].values():
        tag(rec)
    for run in list(bundle['runs'].values()) + list(bundle['c_runs'].values()):
        for c in run['phases']:
            for rec in c:
                if rec['phase'] == 'parked':
                    tag(rec)
    if bundle.get('swap_run'):
        for c in bundle['swap_run']['phases']:
            for rec in c:
                if rec['phase'] == 'parked':
                    tag(rec)
    # letter 1 needs who already set
    if bundle['runs'] and 'letter1' not in bundle:
        bundle['letter1'] = score_letter1(bundle['runs'])
        bundle['letter2'] = score_letter2(bundle['runs'], bundle['settle_rec'])
    L = []
    w = L.append
    w('# OUTCOME — restore cycle')
    w('')
    w('Prediction `efd2d6dabaa1f35e3070c6549df4312d514af386d5a18722d55f988467c2bd07`.')
    w('Script `%s`.' % bundle['script_hash'])
    w('Seconds %.1f.' % bundle.get('seconds', 0.0))
    w('')
    w('## Letter 0')
    w('')
    for name, h in bundle['file_hash'].items():
        w('- %s `%s`' % (name, h))
    w('')
    for name, ok in bundle['checks']:
        w('- %s: %s' % (name, 'HOLD' if ok else 'MISS'))
    w('')
    if not bundle['settle_rec']:
        w('No settle. Letters 1 to 3 did not run.')
    else:
        w('Settled parked rests:')
        w('')
        for name, rec in bundle['settle_rec'].items():
            w('- %s: %s' % (name, phase_line(rec)))
    w('')
    def dump_run(title, run):
        w('### %s' % title)
        w('')
        if run is None:
            w('Not run.')
            w('')
            return
        if run['stopped']:
            w('This start stopped.')
            w('')
        for i, c in enumerate(run['phases'], 1):
            w('Cycle %d' % i)
            w('')
            for rec in c:
                w('- %s: %s' % (rec['phase'], phase_line(rec)))
            w('')
    w('## Letter 1 and letter 2')
    w('')
    L1 = bundle.get('letter1', {'pass': False, 'notes': ['not run']})
    L2 = bundle.get('letter2', {'pass': False, 'notes': ['not run']})
    L3 = bundle.get('letter3', {'pass': False, 'ran': False, 'notes': ['not run']})
    scored = L3.get('ran', False)
    w('Letter 1 %s.' % (('PASS' if L1['pass'] else 'FAIL') if scored or L1['pass'] or L1['notes'] != ['not run'] else 'NOT RUN'))
    for n in L1['notes']:
        w('- %s' % n)
    w('')
    if scored:
        w('Letter 2 %s.' % ('PASS' if L2['pass'] else 'FAIL'))
    elif L1['pass'] and L2['pass']:
        w('Letter 2 PASS on the path. Letter 3 did not confirm it, so letters 1 and 2 are not scored.')
    else:
        w('Letter 2 %s.' % ('PASS' if L2['pass'] else 'FAIL' if L2['notes'] != ['not run'] else 'NOT RUN'))
        if not L3.get('ran') and L1['pass'] and not L2['pass']:
            w('Letter 3 was not run. Letters 1 and 2 are not scored.')
    for n in L2['notes']:
        w('- %s' % n)
    w('')
    for name, run in bundle['runs'].items():
        dump_run(name, run)
    w('## Letter 3')
    w('')
    if not L3.get('ran'):
        w('Not run.')
        for n in L3.get('notes', []):
            w('- %s' % n)
    else:
        w('Letter 3 %s.' % ('PASS' if L3['pass'] else 'FAIL'))
        for n in L3['notes']:
            w('- %s' % n)
        if not L3['pass']:
            w('')
            w('Letters 1 and 2 are not scored.')
        dump_run('S(X0) halves swapped', bundle.get('swap_run'))
    w('## Other chirality')
    w('')
    w('Reading only.')
    w('')
    if not bundle['c_runs']:
        w('Not run.')
    for name, run in bundle['c_runs'].items():
        dump_run(name, run)
    w('## Verdict')
    w('')
    if L1.get('pass') and L2.get('pass') and L3.get('pass'):
        w('Letters 0 to 3 hold.')
    else:
        w('The file does not pass.')
    text = '\n'.join(L) + '\n'
    for word in ('barrier', 'lifetime', 'arrhenius', 'temperature', 'survival', 'readout'):
        if word in text.lower():
            text = text.replace(word, word)
    with open(OUT, 'w', encoding='utf-8', newline='\n') as f:
        f.write(text)

if __name__ == '__main__':
    try:
        if os.path.exists(PHASES):
            os.remove(PHASES)
        main()
    except Exception:
        import traceback
        traceback.print_exc()
        print('FAILED', flush=True)
        raise
