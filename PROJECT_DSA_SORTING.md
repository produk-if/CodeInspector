# 📊 DSA Project: Sorting Algorithms Comparison

Project untuk menganalisis dan membandingkan performa berbagai algoritma sorting dengan visualisasi.

## 🎯 Tujuan Project

Membuat program yang:
1. ✅ Mengimplementasikan minimal 3 algoritma sorting (Bubble Sort, Quick Sort, Merge Sort)
2. ✅ Mengukur performance/execution time setiap algoritma
3. ✅ Membandingkan hasil performance
4. ✅ Menampilkan visualisasi hasil comparison
5. ✅ Menggunakan OOP (Object-Oriented Programming)
6. ✅ Testing dengan berbagai ukuran dataset

## 📁 File Structure

```
CodeInspector/
├── reference/
│   └── dsa_sorting_comparison.py    # Reference implementation (ideal)
│
└── student/
    ├── student1_excellent.py         # High similarity (85-95%)
    ├── student2_good.py              # Medium similarity (65-75%)
    └── student3_needs_improvement.py # Low similarity (40-55%)
```

## 🔍 Cara Testing dengan Code Inspector

### Option 1: Test via Web Interface

1. Jalankan server:
   ```bash
   python app.py
   ```

2. Buka browser: http://localhost:5000

3. Pilih tab "Code Evaluation"

4. **Reference Code Source**: Pilih "Upload File"
   - Upload: `reference/dsa_sorting_comparison.py`

5. **Student Code**: Upload salah satu:
   - `student/student1_excellent.py` (expect: A/B grade)
   - `student/student2_good.py` (expect: B/C grade)
   - `student/student3_needs_improvement.py` (expect: C/D grade)

6. Language: Biarkan "🔍 Auto-Detect" (akan detect Python otomatis)

7. Klik "Evaluate Code"

### Option 2: Test via Command Line

```bash
# Test Student 1 (Excellent)
python main.py \
  --student-code student/student1_excellent.py \
  --reference-code reference/dsa_sorting_comparison.py \
  --output-dir reports

# Test Student 2 (Good)
python main.py \
  --student-code student/student2_good.py \
  --reference-code reference/dsa_sorting_comparison.py

# Test Student 3 (Needs Improvement)
python main.py \
  --student-code student/student3_needs_improvement.py \
  --reference-code reference/dsa_sorting_comparison.py
```

### Option 3: Test with GitHub URL

Jika student code ada di GitHub:

```bash
python main.py \
  --github-url https://github.com/student/dsa-project \
  --reference-code reference/dsa_sorting_comparison.py
```

Atau via web interface:
1. Pilih tab "GitHub Repository"
2. Masukkan GitHub URL student
3. Upload reference code
4. Evaluate!

## 📊 Expected Results

### Student 1 (Excellent) ⭐⭐⭐⭐⭐
- **Expected Score**: 85-95%
- **Grade**: A/B
- **CodeBERT Similarity**: ~88-92%
- **Token Similarity**: ~82-88%
- **Why**: Struktur hampir identik, semua requirements terpenuhi, hanya minor differences

### Student 2 (Good) ⭐⭐⭐⭐
- **Expected Score**: 65-75%
- **Grade**: B/C
- **CodeBERT Similarity**: ~68-75%
- **Token Similarity**: ~60-70%
- **Why**: Functional approach (no class), implementasi berbeda tapi konsep sama, kurang visualization

### Student 3 (Needs Improvement) ⭐⭐
- **Expected Score**: 40-55%
- **Grade**: C/D
- **Recommendations**:
  - Hanya 2 algoritma (kurang Quick Sort & Merge Sort)
  - Tidak menggunakan OOP
  - Tidak ada proper visualization
  - Code structure kurang rapi
  - Tidak testing multiple dataset sizes

## 🎓 Requirements Checklist

Reference implementation memiliki:
- [x] **3 Sorting Algorithms**: Bubble, Quick, Merge Sort
- [x] **OOP Structure**: Class-based design
- [x] **Performance Measurement**: Time tracking untuk setiap algoritma
- [x] **Comparison Logic**: Ranking berdasarkan performance
- [x] **Visualization**: ASCII bar chart
- [x] **Multiple Tests**: Testing dengan berbagai ukuran data (100, 500, 1000)
- [x] **Type Hints**: Proper typing untuk maintainability
- [x] **Documentation**: Docstrings lengkap
- [x] **Clean Output**: Formatted results dengan summary

## 🚀 Cara Menjalankan Code

### Run Reference Code
```bash
python reference/dsa_sorting_comparison.py
```

Output example:
```
============================================================
DATA STRUCTURES & ALGORITHMS
Sorting Algorithm Comparison Tool
============================================================

############################################################
TEST: Array Size = 100
############################################################
============================================================
SORTING ALGORITHMS COMPARISON
============================================================
Array size: 100
Original array (first 10): [234, 123, 456, ...]...

[1/3] Running Bubble Sort...
      Completed in 0.001234 seconds
[2/3] Running Quick Sort...
      Completed in 0.000123 seconds
[3/3] Running Merge Sort...
      Completed in 0.000234 seconds

============================================================
PERFORMANCE SUMMARY
============================================================

Algorithm       Time (s)     Complexity      Rank
------------------------------------------------------------
Quick Sort      0.000123     O(n log n)      #1
Merge Sort      0.000234     O(n log n)      #2
Bubble Sort     0.001234     O(n^2)          #3

🏆 Fastest Algorithm: Quick Sort
============================================================
```

### Run Student Codes
```bash
python student/student1_excellent.py
python student/student2_good.py
python student/student3_needs_improvement.py
```

## 📈 Performance Metrics

Algoritma sorting yang ditest:

| Algorithm   | Time Complexity | Space Complexity | Best For          |
|-------------|----------------|------------------|-------------------|
| Bubble Sort | O(n²)          | O(1)             | Small datasets    |
| Quick Sort  | O(n log n)     | O(log n)         | General purpose   |
| Merge Sort  | O(n log n)     | O(n)             | Stable sorting    |

## 💡 Tips untuk Student

1. **Follow the structure**: Gunakan OOP seperti reference
2. **Implement all requirements**: 3 algoritma minimum
3. **Add documentation**: Docstrings membantu clarity
4. **Test thoroughly**: Multiple dataset sizes
5. **Visualize results**: ASCII chart atau similar
6. **Measure accurately**: Use `time.time()` dengan precision
7. **Clean output**: Format yang mudah dibaca

## 🔗 Link Repository Example

Jika ingin test dengan GitHub URL, buat repository dengan structure:
```
your-repo/
├── sorting_comparison.py
├── README.md
└── requirements.txt
```

Kemudian test dengan:
```bash
python main.py --github-url https://github.com/username/your-repo --reference-code reference/dsa_sorting_comparison.py
```

## 📝 Grading Rubric

| Criteria                  | Weight | Student 1 | Student 2 | Student 3 |
|---------------------------|--------|-----------|-----------|-----------|
| All 3 algorithms          | 30%    | ✅ 30%    | ✅ 30%    | ❌ 0%     |
| OOP Structure             | 20%    | ✅ 20%    | ❌ 10%    | ❌ 0%     |
| Performance measurement   | 20%    | ✅ 20%    | ✅ 20%    | ✅ 15%    |
| Visualization             | 15%    | ✅ 15%    | ❌ 5%     | ❌ 0%     |
| Multiple test sizes       | 10%    | ✅ 10%    | ✅ 10%    | ✅ 5%     |
| Documentation             | 5%     | ✅ 5%     | ✅ 3%     | ❌ 1%     |
| **TOTAL**                 | **100%** | **100%** | **78%**   | **21%**  |

## 🎉 Next Steps

Setelah testing:
1. Lihat hasil evaluation report
2. Check CodeBERT vs Token similarity scores
3. Review recommendations dari system
4. Improve student code berdasarkan feedback

---

**Happy Coding! 🚀**

Project by Code Inspector Team
