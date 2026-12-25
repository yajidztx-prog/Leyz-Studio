# TASK-007 Rancangan Integrasi TimelineIR Knowledge Hub MQI

Ringkasan: layak dimulai bertahap kecil, komponen ada terpisah belum terintegrasi.
Peran: Knowledge Hub mencari teknik dan kandidat aman, TimelineIR kontrak scene timing visual camera transition VO music SFX, MQI evaluasi teknis audio dan isu.
Alur: brief, knowledge search plan, creative synthesis, TimelineIR JSON, renderer existing, MQI report JSON, diagnosis repair decision, rerender bila disetujui.
Kontrak wajib: brief id topic duration format language constraints, knowledge candidates id evidence license risk, timeline scenes id start duration visual camera transition audio, qc media path checks issues severity evidence. Validasi schema, waktu tidak tumpang tindih, status UNKNOWN dipertahankan, kegagalan berhenti dengan blocked atau needs_approval.
Reuse: muse-foundation/src/timeline_ir.py creative_synthesis.py, knowledge_hub_search/scripts/search.py plan.py, mqi-experiment/qc-engine. Kurang: adapter kontrak bersama, schema validator, orkestrator, QC visual naratif, loop repair andal.
Risiko: CPU RAM, SwiftShader, lisensi, salah klasifikasi, klaim melebihi bukti, perubahan pipeline.
Tahapan: 1 schema dan adapter read-only PASS brief kecil menghasilkan TimelineIR valid. 2 hub ke timeline PASS kandidat berlabel bukti lisensi. 3 MQI ke timeline PASS isu terhubung scene dan timestamp. 4 repair terkontrol PASS cacat buatan terdiagnosis dan rerender lolos. FAIL bila data hilang, status UNKNOWN hilang, atau produksi berubah tanpa persetujuan.
Keputusan pengguna: mulai implementasi tahap 1, topik demonstrasi, batas renderer.
Tidak ada kode konfigurasi dependency dataset pipeline scheduler gate diubah.
