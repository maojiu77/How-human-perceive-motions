# Motion Perception Experiment

This repository contains a **browser-based motion perception experiment** implemented using [jsPsych 7.3.0](https://www.jspsych.org/).  
It is designed to study how humans perceive **Human**, **Animal**, and **3D structural** motion when all semantic cues are stripped away.

---

## Run the Experiment
Open the experiment directly in your browser:  
**[Click here to start](https://<your-username>.github.io/motion-experiment/)**

- The experiment will present randomized trials of Human, Animal, and 3D motion.
- At the end, your responses will be automatically **downloaded as a CSV file**.

---

## Project Structure
```
motion-experiment/
├─ index.html              # Main experiment file (jsPsych implementation)
├─ video_list.json         # Metadata of stimuli (not included in this zip)
├─ video_list.py           # Helper script for generating video_list.json
├─ human/                  # Human action point-light videos (to be added)
├─ animal/                 # Animal motion point-light videos (to be added)
├─ 3d/                     # 3D structural motion point-light videos (to be added)
├─ analysis/               # Data analysis and preprocessing
│   ├─ jingcotracker.py    # Co-Tracker script for generating point-light stimuli
│   ├─ logistics regression.py  # Logistic regression analysis script
│   └─ motion_experiment_data.csv # Example dataset collected via jsPsych
└─ README.md               # Project documentation
```

---

## Data Analysis
- The **experiment data** is stored in CSV format, one row per trial.
- Key fields include:
  - `trial_number`, `video_id`, `true_label`
  - `primary_response`, `primary_correct`
  - `subclass_response`, `subclass_correct`
  - `rt_ms`, `difficulty_level`, `judgement_basis`, `confidence_rating`

### Example Analysis (in `/analysis`)
- `logistics regression.py` → Logistic regression on accuracy predictors  
- `jingcotracker.py` → Generate point-light animations with Co-Tracker  
- `motion_experiment_data.csv` → Sample dataset

---

## Notes
- Large video files (>50 MB) should be compressed with `ffmpeg` before committing.  
- GitHub Pages supports **static hosting only** — Python scripts will not run online.  
- All analysis must be performed locally with Python.  

---

## References
- Johansson, G. (1973). Visual perception of biological motion and a model for its analysis. *Perception & Psychophysics, 14*(2), 201–211.  
- Beauchamp, M. S., et al. (2003). FMRI responses to video and point-light displays of moving humans and manipulable objects. *Journal of Cognitive Neuroscience, 15*(7), 991–1001.  
- Troje, N. F. (2019). What is biological motion? *Psychonomic Bulletin & Review, 26*(6), 1577–1584.
