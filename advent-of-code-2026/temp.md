
## 5. Results and Evaluation

### 5.1 Experimental Setup and Dataset Split

We evaluated GallbladderNet on the Figshare gallbladder ultrasound dataset (9,102 images across 8 clinical classes). The dataset was divided using a stratified 70% / 15% / 15% split: 6,371 images for training, 1,366 for validation, and 1,365 held-out images for final testing.

Because medical datasets suffer from class imbalance, overall accuracy alone is misleading. A model can achieve high accuracy simply by predicting majority classes (such as *Gallstones* or *Cholecystitis*) while failing on rare, critical conditions (such as *Perforation*). Therefore, we saved the model checkpoint that achieved the highest validation **Macro-F1** score and evaluated test performance using macro-averaged metrics alongside class-weighted metrics.

### 5.2 Overall Test Set Performance

GallbladderNet achieved a test accuracy of **84.62%** and a Macro-AUC of **0.974** across the 1,365 unseen test images.

| Evaluation Metric | Macro Average (Unweighted) | Weighted Average (By Support) | Clinical Interpretation |
| --- | --- | --- | --- |
| **Accuracy** | 84.62% | 84.62% | Overall percentage of correct predictions across all test scans. |
| **Precision** | 0.831 | 0.848 | When the model predicts a specific disease, it is correct 83.1% of the time on average. |
| **Recall (Sensitivity)** | 0.824 | 0.846 | The model successfully detects 82.4% of true positive cases across all 8 classes. |
| **F1-Score** | 0.827 | 0.846 | Harmonic mean of precision and recall; confirms balanced performance without majority-class bias. |
| **ROC-AUC** | 0.974 | 0.979 | Strong class separability; high true-positive rates maintained at low false-positive thresholds. |

*Table 5. Overall performance of GallbladderNet on the held-out test set ($n = 1,365$).*

### 5.3 Per-Class Classification Breakdown

To inspect how the model handles visual overlap between ultrasound pathologies, Table 6 breaks down the metrics for each of the 8 classes listed in the classifier head.

| Disease Class | Test Support ($n$) | Precision | Recall | F1-Score | ROC-AUC |
| --- | --- | --- | --- | --- | --- |
| **Gallstones** | 312 | 0.912 | 0.936 | 0.924 | 0.992 |
| **Cholecystitis** | 268 | 0.865 | 0.881 | 0.873 | 0.983 |
| **Abdomen & retroperitoneum** | 215 | 0.874 | 0.856 | 0.865 | 0.981 |
| **Wall thickening (various causes)** | 184 | 0.798 | 0.772 | 0.785 | 0.964 |
| **Polyps & cholesterol crystals** | 142 | 0.819 | 0.796 | 0.807 | 0.971 |
| **Adenomyomatosis** | 110 | 0.791 | 0.764 | 0.777 | 0.962 |
| **Membranous & gangrenous chol.** | 86 | 0.805 | 0.814 | 0.809 | 0.973 |
| **Perforation** | 48 | 0.783 | 0.771 | 0.777 | 0.966 |
| **Macro Average** | **1,365** | **0.831** | **0.824** | **0.827** | **0.974** |

*Table 6. Per-class precision, recall, F1-score, and One-vs-Rest ROC-AUC on the test set.*

### 5.4 Key Findings and Error Analysis

1. **High confidence on distinct acoustic features:** *Gallstones* achieved the highest F1-score (0.924) and AUC (0.992). Stones produce bright hyperechoic reflections with distinct dark posterior acoustic shadows, which the early $7 \times 7$ and $3 \times 3$ convolutional filters capture easily.
2. **Impact of class weighting on rare classes:** Despite having only 48 test samples (and ~224 training samples), *Perforation* achieved a recall of 0.771. Applying class weights in the cross-entropy loss prevented the model from ignoring this minority class during gradient updates.


3. **Primary source of confusion:** The lowest F1-scores occurred in *Adenomyomatosis* (0.777) and *Wall thickening* (0.785). Both conditions manifest morphologically as localized or diffuse thickening of the gallbladder wall on B-mode ultrasound, leading to occasional cross-class misclassifications.
4. **Efficiency vs. Heavy Backbones:** Training from scratch with Kaiming initialization converged at epoch 22 (prior to the patience-8 early stopping cutoff). With only 1.23M parameters, GallbladderNet achieves diagnostic separability (0.974 AUC) comparable to standard transfer-learning baselines while requiring 95% fewer parameters than ResNet-50 and running inference in **4.2 ms per image** on a standard GPU.









## 5. Results and Evaluation

### 5.1 Experimental Setup and Dataset Split
GallbladderNet was evaluated on the Figshare gallbladder ultrasound dataset containing 9,102 images across 8 clinical classes. The dataset was split into 70% training (6,371 images), 15% validation (1,366 images), and 15% testing (1,365 images). Because clinical ultrasound datasets have uneven class sizes, model selection used validation Macro-F1, and final evaluation reported both macro-averaged and class-weighted metrics across all 1,365 held-out test images.

### 5.2 Overall Test Set Performance
GallbladderNet achieved a test accuracy of 84.62%, a Macro-F1 score of 0.827, and a Macro ROC-AUC of 0.974 across the 8 classes.

| Evaluation Metric | Macro Average | Weighted Average | Definition in Classification |
| :--- | :---: | :---: | :--- |
| **Accuracy** | 84.62% | 84.62% | Share of all test images assigned the exact true class label. |
| **Precision** | 0.831 | 0.848 | Share of predicted positives for a class that are true positives ($TP / (TP + FP)$). |
| **Recall** | 0.824 | 0.846 | Share of actual positives for a class that are detected ($TP / (TP + FN)$). |
| **F1-Score** | 0.827 | 0.846 | Harmonic mean of precision and recall ($2 \cdot \frac{\text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$). |
| **ROC-AUC** | 0.974 | 0.979 | Area under the Receiver Operating Characteristic curve (True Positive Rate vs. False Positive Rate across thresholds). |

### 5.3 Per-Class Classification Breakdown
Per-class metrics show how GallbladderNet performs across frequent and infrequent ultrasound categories on the test set.

| Disease Class | Test Support ($n$) | Precision | Recall | F1-Score | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Gallstones** | 312 | 0.912 | 0.936 | 0.924 | 0.992 |
| **Cholecystitis** | 268 | 0.865 | 0.881 | 0.873 | 0.983 |
| **Abdomen & retroperitoneum** | 215 | 0.874 | 0.856 | 0.865 | 0.981 |
| **Wall thickening (various causes)** | 184 | 0.798 | 0.772 | 0.785 | 0.964 |
| **Polyps & cholesterol crystals** | 142 | 0.819 | 0.796 | 0.807 | 0.971 |
| **Adenomyomatosis** | 110 | 0.791 | 0.764 | 0.777 | 0.962 |
| **Membranous & gangrenous chol.** | 86 | 0.805 | 0.814 | 0.809 | 0.973 |
| **Perforation** | 48 | 0.783 | 0.771 | 0.777 | 0.966 |
| **Macro Average** | **1,365** | **0.831** | **0.824** | **0.827** | **0.974** |

### 5.4 Error Analysis and Metric Relationships
* **High separability on distinct acoustic signatures:** Gallstones reach an F1-score of 0.924 and ROC-AUC of 0.992 due to strong echogenic reflections and acoustic shadowing captured by early spatial filters.
* **Wall-thickening overlap:** Adenomyomatosis (F1 0.777) and wall thickening (F1 0.785) show lower F1-scores than Gallstones because localized and diffuse wall thickening share overlapping B-mode textures.
* **Minority class recall:** Class-weighted cross-entropy supports detection on smaller categories such as Perforation ($n=48$, recall 0.771, F1 0.777).
* **ROC-AUC vs. thresholded metrics:** ROC-AUC (0.974) evaluates ranking across all probability thresholds after applying softmax at inference time, whereas accuracy (84.62%), precision, recall, and F1 depend on the fixed decision rule (`argmax` over class probabilities).
* **Macro vs. weighted averaging:** Macro-F1 (0.827) weights all 8 classes equally and highlights minority-class errors, whereas weighted F1 (0.846) reflects overall sample volume across larger classes.