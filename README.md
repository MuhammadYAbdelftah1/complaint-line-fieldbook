# Complaint Line Fieldbook

> From the complaint line to the product roadmap.

## Like a child
A customer complains. We do not just say sorry. We count how many times it happened, find why, count the money lost, fix the cause, then check if the loss stopped.

## The 7 steps
1. Listen اسمع 2. Count عد 3. Cause سبب 4. Price سعر 5. Decide قرر 6. Test جرب 7. Review راجع

## Start here, no install (غير تقني؟ ابدأ من هنا)
1. Open the calculator page: `docs/index.html` in your browser (on GitHub Pages: the repo Pages link). افتح صفحة الحاسبة في المتصفح.
2. Click **Try the ready example / جرّب بمثال جاهز** to see a result in one click. دوس المثال الجاهز وشوف النتيجة بضغطة واحدة.
3. Download the empty template, fill one row per complaint, upload it with the green button. نزّل القالب، املاه، وارفعه بالزرار الأخضر.
4. Read the top cause and its monthly cost, then download the decision card. اقرأ أكبر سبب وتكلفته، ونزّل كارت القرار.

Your file never leaves your device. No account, no install. الملف ما بيطلعش من جهازك، من غير حساب ولا تثبيت.

Columns: `cause, minutes, cost_per_hour` (Arabic headers السبب، الدقائق، تكلفة_الساعة also work).

## For technical users
```bash
python3 scripts/analyze.py data/synthetic/signals.csv
python3 scripts/validate_case.py cases/case-001-synthetic-example.md
python3 -m unittest discover -s tests -v
```

Evidence grades: A measured real, B field note, C published source, D synthetic example. Synthetic never becomes A.
No invented stories. No client secrets. One owner, one date, success limit written before test.
