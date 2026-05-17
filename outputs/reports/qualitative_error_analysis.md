# Qualitative Error Analysis

## bert_fresh
Error counts: false_positive=1544, false_negative=1255, boundary_or_surface=411, type_error=71

### boundary_or_surface — doc `140_20210112211712`
- Gold: `test` → **female physical exam**
- Pred: `test` → **Female Exam**
- Similarity: 100.0
- Context:  Female Exam Template - 2 Description: An example/template for a routine normal female physical exam. (Medical Transcription Sample Report) VITAL SIGNS: Blood pressure *, pulse *, 

### boundary_or_surface — doc `140_20210112211712`
- Gold: `problem` → **lesions of lids, lashes, brows, or conjunctivae**
- Pred: `problem` → **lesions of lids**
- Similarity: 100.0
- Context: operative, and communicative. HEENT: Eyes: EOMI. PERRLA. Sclerae nonicteric. No lesions of lids, lashes, brows, or conjunctivae noted. Funduscopic examination unremarkable. Ears: Normal set, shape, TMs, cana

### type_error — doc `151_20210112211713`
- Gold: `test` → **laparoscopy**
- Pred: `treatment` → **laparoscopy**
- Similarity: 100.0
- Context: tion: Cholecystitis with choledocholithiasis. Laparoscopic cholecystectomy with laparoscopy converted to open common bile duct exploration and stone extraction. (Medical T

### type_error — doc `151_20210112211713`
- Gold: `test` → **common bile duct exploration**
- Pred: `treatment` → **common bile duct exploration**
- Similarity: 100.0
- Context: docholithiasis. Laparoscopic cholecystectomy with laparoscopy converted to open common bile duct exploration and stone extraction. (Medical Transcription Sample Report) REASON FOR ADMISSIO

### false_negative — doc `140_20210112211712`
- Gold: `test` → **PERRLA**
- Context:  no apparent distress, calm, cooperative, and communicative. HEENT: Eyes: EOMI. PERRLA. Sclerae nonicteric. No lesions of lids, lashes, brows, or conjunctivae noted. 

### false_negative — doc `140_20210112211712`
- Gold: `treatment` → **dental work**
- Context: se and Sinuses: Negative. Mouth, Tongue, Teeth, and Throat: Negative except for dental work. NECK: Supple and pain free without bruit, JVD, adenopathy or thyroid abnormali

### false_positive — doc `140_20210112211712`
- Pred: `test` → **a routine normal female physical exam**
- Context: mple Name: Normal Female Exam Template - 2 Description: An example/template for a routine normal female physical exam. (Medical Transcription Sample Report) VITAL SIGNS: Blood pressure *, pulse *, 

### false_positive — doc `140_20210112211712`
- Pred: `test` → **RL**
- Context:  apparent distress, calm, cooperative, and communicative. HEENT: Eyes: EOMI. PERRLA. Sclerae nonicteric. No lesions of lids, lashes, brows, or conjunctivae noted.

## llama31_8b__cot_fixed
Error counts: false_negative=11525, false_positive=2032, boundary_or_surface=230, type_error=40

### boundary_or_surface — doc `154_20210112211713`
- Gold: `problem` → **diabetes**
- Pred: `problem` → **history of diabetes**
- Similarity: 100.0
- Context: ed for cardiac catheterization. Coronary artery disease, chest pain, history of diabetes, history of hypertension, history of obesity, a 1.1 cm lesion in the medial asp

### boundary_or_surface — doc `154_20210112211713`
- Gold: `problem` → **hypertension**
- Pred: `problem` → **history of hypertension**
- Similarity: 100.0
- Context: erization. Coronary artery disease, chest pain, history of diabetes, history of hypertension, history of obesity, a 1.1 cm lesion in the medial aspect of the right parietal

### type_error — doc `87_20210112211705`
- Gold: `drug` → **penicillin**
- Pred: `treatment` → **penicillin**
- Similarity: 100.0
- Context: ER with a temperature of 102. She was found to have strep. She was treated with penicillin and sent home. She returned about 8 o'clock after vomiting and a probable seizu

### type_error — doc `sample_2748`
- Gold: `drug` → **Vicodin**
- Pred: `treatment` → **Vicodin**
- Similarity: 100.0
- Context:  Motrin 400 mg q.6h. as needed for pain. The patient was given prescription for Vicodin for any breakthrough or uncontrolled pain. He was given precautions for drowsin

### false_negative — doc `131_20210112211711`
- Gold: `problem` → **weakness**
- Context: ormal ROS Template - 2 Description: Normal review of systems template. Negative weakness, negative fatigue, native malaise, negative chills, negative fever, negative ni

### false_negative — doc `131_20210112211711`
- Gold: `problem` → **fatigue**
- Context: - 2 Description: Normal review of systems template. Negative weakness, negative fatigue, native malaise, negative chills, negative fever, negative night sweats, negati

### false_positive — doc `166_20210112211715`
- Pred: `problem` → **early pregnancy**
- Context: f acute coronary syndrome or unstable angina at this point of time. 2. Possible early pregnancy. The patient's case was discussed with OB/GYN on-call over the phone. Some of t

### false_positive — doc `166_20210112211715`
- Pred: `problem` → **psychosomatic component**
- Context: hest pains, appear to be completely noncardiac. The patient does seem to have a psychosomatic component to her chest pain. There is no evidence of acute coronary syndrome or unstable 

## llama31_8b__few_shot
Error counts: false_positive=6922, false_negative=4101, boundary_or_surface=1788, type_error=470

### boundary_or_surface — doc `154_20210112211713`
- Gold: `problem` → **a 1.1 cm lesion in the medial aspect of the right parietal lobe**
- Pred: `problem` → **lesion**
- Similarity: 100.0
- Context: , chest pain, history of diabetes, history of hypertension, history of obesity, a 1.1 cm lesion in the medial aspect of the right parietal lobe, and deconditioning. (Medical Transcription Sample Report) REASON FOR TRANSFER:

### boundary_or_surface — doc `154_20210112211713`
- Gold: `test` → **MRI of the brain**
- Pred: `test` → **MRI**
- Similarity: 100.0
- Context: 7. Deconditioning. CONSULTATIONS: Cardiology. PROCEDURES: 1. Echocardiogram. 2. MRI of the brain. 3. Lower extremity Duplex ultrasound. HOSPITAL COURSE: Please refer to my H&P 

### type_error — doc `154_20210112211713`
- Gold: `treatment` → **cardiac catheterization**
- Pred: `test` → **cardiac catheterization**
- Similarity: 100.0
- Context: : Discharge Summary Sample Name: Cardiac Transfer Summary Description: Need for cardiac catheterization. Coronary artery disease, chest pain, history of diabetes, history of hypertens

### type_error — doc `157_20210112211713`
- Gold: `treatment` → **GI consult**
- Pred: `test` → **GI consult**
- Similarity: 100.0
- Context: atient to medical floor, NPO, IV antibiotics, IV fluids, hold p.o. medications, GI consult, pain control, Zofran IV p.r.n., bedrest, DVT prophylaxis, check blood and urin

### false_negative — doc `131_20210112211711`
- Gold: `problem` → **strokes**
- Context: e syncope, negative seizures, negative weakness, negative tremor. No history of strokes, no history of other neurologic conditions. EYES: Negative visual changes, nega

### false_negative — doc `131_20210112211711`
- Gold: `problem` → **other neurologic conditions**
- Context: zures, negative weakness, negative tremor. No history of strokes, no history of other neurologic conditions. EYES: Negative visual changes, negative diplopia, negative scotomata, negative

### false_positive — doc `154_20210112211713`
- Pred: `test` → **cardiac catheterization**
- Context: : Discharge Summary Sample Name: Cardiac Transfer Summary Description: Need for cardiac catheterization. Coronary artery disease, chest pain, history of diabetes, history of hypertens

### false_positive — doc `157_20210112211713`
- Pred: `treatment` → **IV antibiotics**
- Context: rocardiogram. 9. Osteoarthrosis. PLAN: Admit the patient to medical floor, NPO, IV antibiotics, IV fluids, hold p.o. medications, GI consult, pain control, Zofran IV p.r.n., 

## llama31_8b__guideline_fixed
Error counts: false_negative=9891, false_positive=2908, boundary_or_surface=857, type_error=218

### boundary_or_surface — doc `131_20210112211711`
- Gold: `problem` → **other neurologic conditions**
- Pred: `problem` → **neurologic conditions**
- Similarity: 100.0
- Context: zures, negative weakness, negative tremor. No history of strokes, no history of other neurologic conditions. EYES: Negative visual changes, negative diplopia, negative scotomata, negative

### boundary_or_surface — doc `131_20210112211711`
- Gold: `problem` → **palpations**
- Pred: `problem` → **palpitations**
- Similarity: 90.9
- Context: at. CARDIOVASCULAR: Negative chest pain, negative dyspnea on exertion, negative palpations, negative edema. No history of heart attack, no history of arrhythmias, no hist

### type_error — doc `157_20210112211713`
- Gold: `test` → **lipase count**
- Pred: `problem` → **lipase count**
- Similarity: 100.0
- Context:  evaluation in the emergency room, was found to have a high amylase, as well as lipase count and she is being admitted for management of acute pancreatitis. (Medical Transc

### type_error — doc `157_20210112211713`
- Gold: `test` → **potassium chloride**
- Pred: `problem` → **potassium chloride**
- Similarity: 100.0
- Context: : general medicine, leukocytosis, abdominal pain, lipase count, platelet count, potassium chloride, acute pancreatitis, vomiting, abdominal, dementia, amylase, lipase, pancreatit

### false_negative — doc `131_20210112211711`
- Gold: `problem` → **bruisability**
- Context: ce. HEMATOPOIETIC: Negative bleeding, negative lymph node enlargement, negative bruisability. NEUROLOGIC: Negative headaches, negative syncope, negative seizures, negative 

### false_negative — doc `131_20210112211711`
- Gold: `test` → **psychiatric evaluation**
- Context: in, negative stiffness, negative weakness, negative back pain. PSYCHIATRIC: See psychiatric evaluation. ENDOCRINE: No history of diabetes mellitus, no history of thyroid problems, no

### false_positive — doc `131_20210112211711`
- Pred: `problem` → **bruising**
- Context: Sample Type / Medical Specialty: General Medicine Sample Name: Normal ROS Templa  [... middle of note truncated for context length ...]  ar, integumentary, negative weakness, neurologic, throat, psychiatric, weakness,

### false_positive — doc `151_20210112211713`
- Pred: `problem` → **gallbladder**
- Context: mon bile duct. She subsequently went for a HIDA scan to rule out cholecystitis. Gallbladder was filled but was unable to empty into the small bowel consistent with the com

## llama31_8b__html_span
Error counts: false_positive=8255, false_negative=4494, boundary_or_surface=2242, type_error=509

### boundary_or_surface — doc `131_20210112211711`
- Gold: `problem` → **other neurologic conditions**
- Pred: `problem` → **neurologic conditions**
- Similarity: 100.0
- Context: zures, negative weakness, negative tremor. No history of strokes, no history of other neurologic conditions. EYES: Negative visual changes, negative diplopia, negative scotomata, negative

### boundary_or_surface — doc `131_20210112211711`
- Gold: `problem` → **palpations**
- Pred: `problem` → **palpitations**
- Similarity: 90.9
- Context: at. CARDIOVASCULAR: Negative chest pain, negative dyspnea on exertion, negative palpations, negative edema. No history of heart attack, no history of arrhythmias, no hist

### type_error — doc `140_20210112211712`
- Gold: `test` → **pulse**
- Pred: `problem` → **pulse**
- Similarity: 100.0
- Context: ical exam. (Medical Transcription Sample Report) VITAL SIGNS: Blood pressure *, pulse *, respirations *, temperature *. GENERAL APPEARANCE: Alert and in no apparent 

### type_error — doc `151_20210112211713`
- Gold: `test` → **laparoscopy**
- Pred: `treatment` → **laparoscopy**
- Similarity: 100.0
- Context: tion: Cholecystitis with choledocholithiasis. Laparoscopic cholecystectomy with laparoscopy converted to open common bile duct exploration and stone extraction. (Medical T

### false_negative — doc `131_20210112211711`
- Gold: `problem` → **STDs**
- Context: uency, negative urgency, negative dysuria, negative incontinence. No history of STDs. MUSCULOSKELETAL: Negative myalgia, negative joint pain, negative stiffness, ne

### false_negative — doc `131_20210112211711`
- Gold: `problem` → **myalgia**
- Context: e dysuria, negative incontinence. No history of STDs. MUSCULOSKELETAL: Negative myalgia, negative joint pain, negative stiffness, negative weakness, negative back pain

### false_positive — doc `140_20210112211712`
- Pred: `problem` → *****
- Context: hysical exam. (Medical Transcription Sample Report) VITAL SIGNS: Blood pressure *, pulse *, respirations *, temperature *. GENERAL APPEARANCE: Alert and in no ap

### false_positive — doc `140_20210112211712`
- Pred: `problem` → **supraclavicular adenopathy**
- Context: ndisplaced. Chest wall unremarkable to inspection and palpation. No axillary or supraclavicular adenopathy detected. BREASTS: In the seated and supine position unremarkable. ABDOMEN: No 

## llama31_8b_qlora__finetuned
Error counts: false_negative=1614, false_positive=998, boundary_or_surface=243, type_error=91

### boundary_or_surface — doc `140_20210112211712`
- Gold: `test` → **stool**
- Pred: `test` → **Hemoccult-negative stool**
- Similarity: 100.0
- Context: e. RECTAL: Negative to 7 cm by gloved digital palpation with Hemoccult-negative stool. EXTREMITIES: Good distal pulse and perfusion without evidence of edema, cyanos

### boundary_or_surface — doc `140_20210112211712`
- Gold: `problem` → **any premalignant or malignant condition**
- Pred: `problem` → **premalignant or malignant condition**
- Similarity: 100.0
- Context: s lucid and rational. Gait and station are unremarkable. SKIN: Unremarkable for any premalignant or malignant condition with normal changes for age. Keywords: general medicine, heent, general appeara

### type_error — doc `151_20210112211713`
- Gold: `test` → **laparoscopy**
- Pred: `treatment` → **laparoscopy**
- Similarity: 100.0
- Context: tion: Cholecystitis with choledocholithiasis. Laparoscopic cholecystectomy with laparoscopy converted to open common bile duct exploration and stone extraction. (Medical T

### type_error — doc `151_20210112211713`
- Gold: `test` → **common bile duct exploration**
- Pred: `treatment` → **common bile duct exploration**
- Similarity: 100.0
- Context: docholithiasis. Laparoscopic cholecystectomy with laparoscopy converted to open common bile duct exploration and stone extraction. (Medical Transcription Sample Report) REASON FOR ADMISSIO

### false_negative — doc `140_20210112211712`
- Gold: `test` → **EOMI**
- Context: and in no apparent distress, calm, cooperative, and communicative. HEENT: Eyes: EOMI. PERRLA. Sclerae nonicteric. No lesions of lids, lashes, brows, or conjunctivae

### false_negative — doc `140_20210112211712`
- Gold: `test` → **PERRLA**
- Context:  no apparent distress, calm, cooperative, and communicative. HEENT: Eyes: EOMI. PERRLA. Sclerae nonicteric. No lesions of lids, lashes, brows, or conjunctivae noted. 

### false_positive — doc `151_20210112211713`
- Pred: `treatment` → **laparoscopy**
- Context: tion: Cholecystitis with choledocholithiasis. Laparoscopic cholecystectomy with laparoscopy converted to open common bile duct exploration and stone extraction. (Medical T

### false_positive — doc `151_20210112211713`
- Pred: `treatment` → **open common bile duct exploration**
- Context: choledocholithiasis. Laparoscopic cholecystectomy with laparoscopy converted to open common bile duct exploration and stone extraction. (Medical Transcription Sample Report) REASON FOR ADMISSIO
