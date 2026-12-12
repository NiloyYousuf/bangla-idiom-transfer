# What carries over from English to Bangla?

Code for the paper "What carries over from English to Bangla? Reading, hiding and erasing idiom meaning in language
model representations" by Syed Rifat Raiyan and Yousuf Ibne Kamal Niloy.

## How to run

You need Python 3.10, Git, a bash shell and one NVIDIA GPU (we used an RTX 3090, 24 GB, with CUDA 12.4). The full run
takes many hours and downloads several gigabytes of model weights.

1. Get the code.

   ```bash
   git clone https://github.com/NiloyYousuf/bangla-idiom-transfer.git
   cd bangla-idiom-transfer
   ```

2. Install the packages.

   ```bash
   python -m venv .venv
   source .venv/bin/activate        # in Git Bash on Windows: source .venv/Scripts/activate
   pip install torch==2.6.0 --index-url https://download.pytorch.org/whl/cu124
   pip install -r requirements.txt
   ```

3. Download the data, the public Bagdhara collection (CC BY-SA 4.0).

   ```bash
   python run_research.py download-data --out outputs/download
   ```

   The command prints the folder it downloaded to. The paper uses the JSON export dated 1 March 2026
   (10,359 records); a later export may give different numbers.

4. Run everything.

   ```bash
   bash reproduce.sh path/to/bagdhara_export.json
   ```

   If the run stops, run the same command again; it resumes from its checkpoints.

The results are written to `outputs/`, `results/` and `followup/results_followup/`.
