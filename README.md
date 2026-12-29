# Titanic-Survival-Prediction

## Project Overview
Project ini bertujuan untuk memprediksi kemungkinan penumpang kapal Titanic selamat atau tidak menggunakan algoritma Machine Learning dengan pendekatan klasifikasi. Prediksi dilakukan berdasarkan informasi penumpang, seperti usia, jenis kelamin, kelas tiket, dan beberapa fitur lainnya.

Dalam project ini, digunakan tiga algoritma klasifikasi, yaitu Logistic Regression, Decision Tree, dan Random Forest. Ketiga model dibandingkan berdasarkan metrik evaluasi Accuracy, Precision, Recall, dan F1-Score untuk mengetahui model dengan performa terbaik.

Model terpilih kemudian digunakan untuk memprediksi status keselamatan penumpang pada dataset test
## Dataset
Dataset yang digunakan dalam project ini bersumber dari Kaggle melalui kompetisi Titanic - Machine Learning from Disaster. Dataset berisi informasi penumpang kapal Titanic yang dibagi menjadi dua file, yaitu train.csv dan test.csv.

File train.csv terdiri dari 891 baris dan 12 kolom, sedangkan test.csv terdiri dari 418 baris dan 11 kolom. Dataset ini memuat informasi penumpang, seperti identitas, jenis kelamin, usia, kelas tiket, jumlah anggota keluarga yang ikut berlayar, tarif tiket, dan pelabuhan keberangkatan. Pada data training juga terdapat kolom Survived yang digunakan sebagai target prediksi.

Adapun variabel yang tersedia dalam dataset meliputi:
| **Variable** | **Definition**                                  | **Key**                                        |
| ------------ | ----------------------------------------------- | ---------------------------------------------- |
| survival     | Survival                                        | 0 = No, 1 = Yes                                |
| pclass       | Ticket class                                    | 1 = 1st, 2 = 2nd, 3 = 3rd                      |
| sex          | Sex                                             | -                                              |
| age          | Age in years                                    | -                                              |
| sibsp        | Number of siblings / spouses aboard the Titanic | -                                              |
| parch        | Number of parents / children aboard the Titanic | -                                              |
| ticket       | Ticket number                                   | -                                              |
| fare         | Passenger fare                                  | -                                              |
| cabin        | Cabin number                                    | -                                              |
| embarked     | Port of Embarkation                             | C = Cherbourg, Q = Queenstown, S = Southampton |

variable survival digunakan sebagai target sedangkat variable lainnya sebagia kandidat fitur. 
## Tools & Libraries

Project ini menggunakan Python sebagai bahasa pemrograman dengan bantuan beberapa tools dan library berikut:

| Tools / Libraries | Kegunaan |
|:---|:---|
| Google Colab | Menjalankan dan mengembangkan kode Python secara online. |
| Pandas | Membaca, mengolah, dan menganalisis dataset. |
| NumPy | Melakukan operasi numerik dan pengolahan data. |
| Matplotlib | Membuat visualisasi data dalam bentuk grafik. |
| Seaborn | Membuat visualisasi statistik dan eksplorasi data. |
| Scikit-learn | Melakukan preprocessing, membangun model Machine Learning, dan mengevaluasi performanya. |

**Algoritma yang digunakan:**
- Logistic Regression
- Decision Tree
- Random Forest
## Project Workflow

## Model Comparison

## Results

## Conclusion
