---
layout: thtt_article
title: "Điều thú vị từ \"giao điểm ba đường phân giác của tam giác\" áp dụng trong một số bài tập về đường tròn"
slug: 01-dieu-thu-vi-tu-giao-diem-ba-duong-phan-giac-cua-tam-giac
section: "Dành cho Trung học Cơ sở"
author: "Ngô Văn Điểm (GV THCS Lê Ninh, Kinh Môn, Hải Dương)"
issue: 491
month: "05"
year: 2018
magazine_pages: "1–2"
pages: [3, 4]
lang: vi
permalink: /thtt/491/01-dieu-thu-vi-tu-giao-diem-ba-duong-phan-giac-cua-tam-giac/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Trong chương trình môn Toán lớp 9, kiến thức về đường tròn được nhắc đến nhiều trong các đề thi. Bài viết này, xin chia sẻ cùng bạn đọc *Điều thú vị từ giao điểm ba đường phân giác của tam giác, áp dụng trong một số bài tập về đường tròn*. Ta xét bài toán gốc:

*Cho tam giác nhọn $ABC$ nội tiếp đường tròn $(O)$; tia phân giác của góc $\widehat{BAC}$ cắt cạnh $BC$ tại $E$, cắt đường tròn $(O)$ tại $D$ ($D \neq A$), điểm $I$ trên đoạn $AE$. Chứng minh rằng $I$ là tâm đường tròn nội tiếp tam giác $ABC$ khi và chỉ khi $DB = DC = DI$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-01-bai-toan-goc.svg' | relative_url }}" alt="Hình vẽ bài toán gốc: tam giác ABC nội tiếp đường tròn (O) với tâm nội tiếp I và điểm D">
  <figcaption>Bài toán gốc: $I$ là tâm đường tròn nội tiếp $\triangle ABC \Leftrightarrow DB = DC = DI$</figcaption>
</figure>

**Hướng dẫn giải.**

Ta có $AD$ là tia phân giác của góc $\widehat{BAC} \Leftrightarrow DB = DC$.

$\widehat{BAD} = \widehat{CAD} = \widehat{CBD}$ (góc nội tiếp cùng chắn $\wideparen{DC}$);

$$\widehat{BID} = \frac{\widehat{A}}{2} + \widehat{ABI}$$

(góc ngoài của $\triangle ABI$);

$$\widehat{IBD} = \widehat{IBC} + \widehat{CBD} = \widehat{IBC} + \frac{\widehat{A}}{2}.$$

$$DB = DI \Leftrightarrow \triangle DBI \text{ cân tại } D \Leftrightarrow \frac{\widehat{A}}{2} + \widehat{ABI} = \widehat{IBC} + \frac{\widehat{A}}{2}$$

$$\Leftrightarrow \widehat{ABI} = \widehat{IBC} \Leftrightarrow BI \text{ là phân giác của } \widehat{ABC} \Leftrightarrow I \text{ là tâm đường tròn nội tiếp } \triangle ABC.$$

**Nhận xét.** Điều thú vị từ tính chất trên là *"$I$ là tâm đường tròn nội tiếp tam giác $ABC$ khi và chỉ khi $DB = DC = DI$"* được vận dụng trong một số bài tập về đường tròn, nếu không để ý đến sẽ khó khăn cho việc phân tích, tìm tòi lời giải của bài toán. Sau đây, ta sẽ vận dụng tính chất này để giải một số bài tập sau:

### Bài tập 1
Gọi $I, O$ lần lượt là tâm đường tròn nội tiếp và tâm đường tròn ngoại tiếp tam giác nhọn $ABC$. Tia $AI$ cắt đường tròn $(O)$ tại $K$ ($K \neq A$), gọi $J$ là điểm đối xứng của $I$ qua $K$. Chứng minh rằng: tam giác $IJB$ vuông tại $B$. *(Trích câu 4 – Đề thi tuyển sinh vào lớp 10 chuyên KHTN, ĐHQG TP. Hồ Chí Minh năm học 2004–2005)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-02-bai-tap-1.svg' | relative_url }}" alt="Hình vẽ Bài tập 1: tam giác IJB vuông tại B">
  <figcaption>Hình vẽ Bài tập 1</figcaption>
</figure>

**Hướng dẫn giải.** Vì $I$ là tâm đường tròn nội tiếp $\triangle ABC \Rightarrow KB = KI = KC$ (theo bài toán gốc).

Xét $\triangle IBJ$ có

$$KB = KI = KJ = \frac{1}{2}IJ,$$

suy ra $\triangle IBJ$ vuông tại $B$.

**Nhận xét.** Trong lời giải trên ta đã nhờ vào tính chất *"Vì $I$ là tâm đường tròn nội tiếp tam giác $ABC$ suy ra $KB = KC = KI$"* (theo bài toán gốc). Tiếp tục ta vận dụng tính chất trên để giải bài toán "hay" và khó hơn sau:

### Bài tập 2
Cho $BC$ là dây cung cố định của đường tròn $(O; R)$ ($BC$ không đi qua tâm $O$), $A$ là điểm chuyển động trên cung lớn $BC$; $D, E$ lần lượt là điểm chính giữa các cung nhỏ $BA, CA$; $I$ là giao điểm của $BE$ và $CD$. Chứng minh rằng:
a) $I$ nằm trên một đường tròn cố định.
b) Xác định vị trí của $A$ để $AI$ có độ dài lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-03-bai-tap-2.svg' | relative_url }}" alt="Hình vẽ Bài tập 2: quỹ tích điểm I">
  <figcaption>Hình vẽ Bài tập 2</figcaption>
</figure>

**Hướng dẫn giải.**
a) Ta có $\widehat{ABE} = \widehat{CBE}$ (hai góc nội tiếp chắn 2 cung bằng nhau), $\Rightarrow BE$ là tia phân giác $\widehat{ABC}$.

Tương tự $CD$ là tia phân giác $\widehat{ACB}$. Gọi giao điểm của $AI$ với đường tròn $(O)$ là $K$ ($K \neq A$), vì $I$ là tâm đường tròn nội tiếp $\triangle ABC$ suy ra $AK$ là tia phân giác của $\widehat{BAC}$ suy ra $K$ cố định. Mặt khác $KB = KI = KC$ (theo bài toán gốc) mà $K$ cố định, $B$ cố định nên độ dài đoạn $KB$ không đổi. Vậy $I$ chuyển động trên đường tròn $(K; KB)$ cố định.

b) Ta có $AI = AK - KI = AK - KB$ mà $KB$ không đổi nên để $AI \max \Leftrightarrow AK \max \Leftrightarrow AK$ là đường kính $\Leftrightarrow A$ là điểm đối xứng với $K$ qua $O$.

**Nhận xét.** Đến đây bước đầu ta đã thấy được "điều thú vị" từ tính chất của giao điểm ba đường phân giác của tam giác, áp dụng trong một số bài tập về đường tròn. Sau đây, chúng ta sẽ tìm hiểu sự thú vị của tính chất trên ở một số bài tập ở mức độ khó hơn:

### Bài tập 3
Cho tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$. Gọi $M, N, P$ theo thứ tự là các điểm chính giữa của các cung $\wideparen{AB}, \wideparen{BC}, \wideparen{CA}$; $E$ là giao điểm của $MN$ với $AB$, $F$ là giao điểm của $NP$ với $AC$ và $I$ là tâm đường tròn nội tiếp tam giác $ABC$. Chứng minh ba điểm $E, I, F$ thẳng hàng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-04-bai-tap-3.svg' | relative_url }}" alt="Hình vẽ Bài tập 3: ba điểm E, I, F thẳng hàng">
  <figcaption>Hình vẽ Bài tập 3</figcaption>
</figure>

**Hướng dẫn giải.** Vì $I$ là tâm đường tròn nội tiếp $\triangle ABC$, $AI$ cắt đường tròn $(O)$ tại $N$ ($N \neq A$) $\Rightarrow NB = NI$ (theo bài toán gốc).

Chứng minh tương tự: $MB = MI$.

Suy ra $MN$ là đường trung trực của $BI \Rightarrow EB = EI \Rightarrow \widehat{EIB} = \widehat{ABI} = \widehat{CBI} \Rightarrow IE \parallel BC$. Chứng minh tương tự có $IF \parallel BC$. Suy ra ba điểm $E, I, F$ thẳng hàng.

### Bài tập 4
Cho tam giác $ABC$ có ba góc nhọn nội tiếp đường tròn $(O)$, gọi $P, Q, R$ lần lượt là điểm chính giữa các cung nhỏ $BC, CA, AB$. $I$ là giao điểm của $BQ$ và $CR$. Chứng minh rằng:

$$AP + BQ + CR > AB + BC + CA.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-05-bai-tap-4.svg' | relative_url }}" alt="Hình vẽ Bài tập 4: bất đẳng thức AP + BQ + CR > AB + BC + CA">
  <figcaption>Hình vẽ Bài tập 4</figcaption>
</figure>

**Hướng dẫn giải.** Vì $I$ là tâm đường tròn nội tiếp $\triangle ABC$, tia $AI$ cắt đường tròn tại $P$ nên $PB = PI = PC \Rightarrow 2PI = PB + PC > BC$.

Chứng minh tương tự:

$$2QI = QA + QC > AC, \quad 2RI = RA + RB > AB$$

$$\Rightarrow PI + QI + RI > \frac{BC + AC + AB}{2}.$$

Ta có:

$$AP + BQ + CR = AI + IP + BI + IQ + CI + IR$$

$$= (PI + QI + RI) + \frac{AI + IC}{2} + \frac{AI + IB}{2} + \frac{IB + IC}{2}$$

$$> \frac{BC + AC + AB}{2} + \frac{AC}{2} + \frac{AB}{2} + \frac{BC}{2}.$$

Vậy $AP + BQ + CR > AB + BC + CA$. (đpcm)

### Bài tập 5
Gọi $I$ và $O$ lần lượt là tâm đường tròn nội tiếp và ngoại tiếp tam giác $ABC$ không đều. Chứng minh rằng: $\widehat{AIO} \le 90^\circ \Leftrightarrow 2BC \le AB + CA$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-06-bai-tap-5a.svg' | relative_url }}" alt="Hình vẽ Bài tập 5: điều kiện góc AIO không vượt quá 90 độ">
  <figcaption>Hình vẽ Bài tập 5</figcaption>
</figure>

**Hướng dẫn giải.** Kéo dài $AI$ cắt đường tròn $(O)$ tại $D$. Ta chứng minh được: $DB = DI = DC$ (theo bài toán gốc).

Áp dụng Định lý Ptolemy cho tứ giác $ABDC$ nội tiếp ta được:

$$AB \cdot DC + AC \cdot BD = AD \cdot BC \Rightarrow DI(AB + AC) = AD \cdot BC.$$

Ta có $\widehat{AIO} \le 90^\circ \Leftrightarrow AI \ge ID \Leftrightarrow (AD - ID) \ge ID$

$$\Leftrightarrow 2 \le \frac{AD}{DI} = \frac{AB + AC}{BC} \Leftrightarrow 2BC \le AB + AC. \quad (\text{đpcm})$$

### Bài tập 6 *(IMO 2006 — in là Bài tập 5 trong bản gốc)*
Cho tam giác $ABC$ ngoại tiếp đường tròn tâm $I$; Gọi $P$ là một điểm trong tam giác nhọn $ABC$ thỏa mãn:

$$\widehat{PBA} + \widehat{PCA} = \widehat{PBC} + \widehat{PCB} \quad (*).$$

Chứng minh rằng: $AP \ge AI$, đẳng thức xảy ra khi nào?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/491/figures/hinh-07-bai-tap-5b-imo2006.svg' | relative_url }}" alt="Hình vẽ Bài tập IMO 2006">
  <figcaption>Hình vẽ Bài tập IMO 2006</figcaption>
</figure>

**Hướng dẫn giải.** Gọi $D$ là giao điểm của $AI$ với đường tròn $(O)$ ngoại tiếp tam giác $ABC$ ($D \neq A$). Ta có:

$$\widehat{PBA} + \widehat{PCA} + \widehat{PBC} + \widehat{PCB} = \widehat{B} + \widehat{C},$$

hay $2(\widehat{PBC} + \widehat{PCB}) = \widehat{B} + \widehat{C}$.

Ta có

$$\widehat{BPC} = 180^\circ - (\widehat{PBC} + \widehat{PCB}) = 180^\circ - \frac{\widehat{B} + \widehat{C}}{2} = 90^\circ + \frac{\widehat{A}}{2}.$$

Mặt khác $\widehat{BIC} = 90^\circ + \dfrac{\widehat{A}}{2}$ nên $\widehat{BPC} = \widehat{BIC}$, suy ra $B, P, I, C$ cùng nằm trên một đường tròn. $(1)$

Mà $I$ là tâm đường tròn nội tiếp $\triangle ABC$, tia $AI$ cắt đường tròn $(O)$ tại $D \Rightarrow DB = DC = DI$. $(2)$ (theo bài toán gốc).

Từ $(1)$ và $(2)$ suy ra $D$ là tâm đường tròn ngoại tiếp tứ giác $BIPC \Rightarrow DI = DP$. Ta có:

$$AP + PD \ge AD = AI + ID \Rightarrow AP \ge AI,$$

đẳng thức xảy ra khi $P \equiv I$.

Mời các bạn tiếp tục khai thác "Điều thú vị từ giao điểm ba đường phân giác của tam giác, áp dụng trong một số bài tập về đường tròn" để thấy được cái hay, cái đẹp trong toán học.
