# Godot GDScript Code Completion – Training Repo
Optimiert für Paperspace A4000 (16GB) mit Unsloth QLoRA

Ziel:
- **Continued Pretraining (CLM)** auf Godot-Projekten (Repo-Struktur + Dateien + Code-Fences),
  um **GDScript Code Completion** und Godot-spezifisches Kontextverständnis zu verbessern.

Dataset:
- `wallstoneai/godot-gdscript-dataset` (Hugging Face)

Hardware:
- Paperspace A4000 (16GB VRAM)
- empfohlen: QLoRA (4-bit) + LoRA Adapter
- seq_len: 2048 (stabil). 4096 ist möglich, aber auf A4000 nicht immer stressfrei.

---
## 1) Paperspace Template
Wähle beim Start der Instanz:
- **Start from Scratch**

---
## 2) Setup
```bash
git clone https://github.com/<DEIN-USER>/godot-code-completion-training.git
cd godot-code-completion-training
bash scripts/install_unsloth.sh
```

Danach Kernel/Jupyter neu starten.

---
## 3) Environment Check
Notebook:
- `notebooks/00_env_check.ipynb`

oder:
```bash
python scripts/env_check.py
```

---
## 4) Training (CLM)
Notebook:
- `notebooks/10_clm_code_completion_unsloth.ipynb`

Output:
- `runs/clm_adapter/`

Hinweise:
- Wir lassen die Rohdateien unverändert und nutzen `packing=True`, um effizient zu trainieren.
- Optional wird ein Prefix `[GODOT_VERSION=3|4]` ergänzt (on-the-fly), um Versionen stabiler zu trennen.

---
## 5) Completion Test
Notebook:
- `notebooks/90_inference_completion.ipynb`

oder CLI:
```bash
python scripts/sanity_completion.py \
  --base_model unsloth/Llama-3.2-3B-Instruct \
  --adapter runs/clm_adapter
```

---
## Empfehlungen für A4000 (16GB)
- Base Model: 3B ist sehr stabil; 8B ist möglich mit 2048 seq_len + QLoRA
- Wenn OOM:
  - `max_seq_length` senken (2048 → 1536)
  - `gradient_accumulation_steps` erhöhen
  - LoRA `r` reduzieren (16 → 8)

---
## Lizenz / Hinweise
- Beachte die Lizenzbedingungen des Base Models und des Datasets.
- CLM verbessert Code Completion und Domain-Wissen, ist aber kein Instruction-Tuning.
