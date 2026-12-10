# Data and model access

- Public original EEG dataset: PhysioNet EEG Motor Movement/Imagery Dataset, https://physionet.org/content/eegmmidb/1.0.0/ . Follow its data-use and citation terms.
- Published notebook and checkpoint files: ../../02_EEG_Classification/.
- Historical prediction tables and evaluation artifacts: ../../09_Experimental_Results/.
- The existing demonstration code also expects `ITAI3374_EEG_Final_Capstone.zip`, containing the two checkpoints, independent evaluation prediction table and preprocessed images. It is not interchangeable with the raw PhysioNet download. The archive has been located on the project operator's Windows computer; a verified public download has not yet been established. To make the EEG demo independently runnable, publish the approved archive as a GitHub Release asset after inspecting contents and redistribution rights, then add its verified link and SHA-256 here.
- Local Qwen model: `ollama pull qwen2.5:0.5b`. Historical model tag alone does not establish identical weights; compare the recorded model identifier.

Use public or synthetic approved data only. The project is an academic prototype and not a diagnostic system.
