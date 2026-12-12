---
layout: thtt_article
title: "Khai thác sâu thêm từ một bài toán hình học 9"
slug: 01-khai-thac-sau-them-tu-mot-bai-toan-hinh-hoc-9
section: "Dành cho Trung học cơ sở"
author: "Hà Văn Nhân (GV THCS Hoằng Xuân, Hoằng Hóa, Thanh Hóa)"
issue: 473
month: "11"
year: 2016
magazine_pages: "1–2"
pages: [3, 4]
lang: vi
permalink: /thtt/473/01-khai-thac-sau-them-tu-mot-bai-toan-hinh-hoc-9/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Chúng ta bắt đầu từ một bài toán trong Sách giáo khoa:

*Cho tam giác đều $ABC$ nội tiếp đường tròn $(O)$ và $M$ là một điểm của cung nhỏ $BC$. Trên $MA$ lấy điểm $D$ sao cho $MD = MB$.*

a) *Tam giác $MBD$ là tam giác gì?*  
b) *Chứng minh rằng $\triangle BDA = \triangle BMC$.*  
c) *Chứng minh $MA = MB + MC$.*

*(Bài tập 20 – Sách bài tập Toán 9 – Tập II).*

Trong bài toán trên, nếu lấy kết quả "$MA = MB + MC$" làm tiền đề cho việc khai thác các bài toán mới thì ta có các kết quả sau:

### Bài 1
*Cho tam giác đều $ABC$ nội tiếp đường tròn $(O)$ cố định; $M$ là một điểm thuộc cung nhỏ $BC$. Xác định vị trí của điểm $M$ để:*

a) *Chu vi của $\triangle MBC$ đạt giá trị lớn nhất.*  
b) *Tổng $MA + MB + MC$ đạt giá trị lớn nhất.*

**Gợi ý.**  
a) (h.1) Chu vi của $\triangle MBC$ đạt giá trị lớn nhất $\Leftrightarrow MB + MC$ lớn nhất $\Leftrightarrow MA$ lớn nhất $\Leftrightarrow M$ là trung điểm của cung nhỏ $\widehat{BC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác đều ABC nội tiếp (O) và điểm M trên cung nhỏ BC">
  <figcaption>Hình 1</figcaption>
</figure>

b) Làm tương tự.

Nếu kết hợp với BĐT Cauchy thì ta có kết quả:

$$MA = MB + MC \ge 2\sqrt{MB \cdot MC}.$$

Đẳng thức xảy ra khi $M$ nằm chính giữa cung nhỏ $BC$ và khi đó $MA$ cũng đạt giá trị lớn nhất. Từ đó ta có bài toán sau:

### Bài 2
*Cho tam giác đều $ABC$ nội tiếp đường tròn $(O; R)$ cố định; $M$ là một điểm thuộc cung nhỏ $\widehat{BC}$. Tìm giá trị lớn nhất của $MA \cdot MB \cdot MC$.*

Nếu gọi $E = MA \cap BC$ (h.2) thì:

$$\triangle BME \backsim \triangle AMC \Rightarrow \frac{MB}{ME} = \frac{MA}{MC} = \frac{MB + MC}{MC}$$

$$\Rightarrow \frac{1}{ME} = \frac{MB + MC}{MB \cdot MC} = \frac{1}{MB} + \frac{1}{MC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/hinh-2.svg' | relative_url }}" alt="Hình 2 — Giao điểm E của MA với BC và điểm chính giữa F của cung BC">
  <figcaption>Hình 2</figcaption>
</figure>

Từ đó ta có:

### Bài 3
*Cho tam giác đều $ABC$ nội tiếp đường tròn $(O)$; $M$ là một điểm thuộc cung nhỏ $BC$. Các đoạn thẳng $MA$ và $BC$ cắt nhau tại $E$. Chứng minh rằng:*

$$\frac{1}{ME} = \frac{1}{MB} + \frac{1}{MC}.$$

Gọi $F$ là điểm chính giữa của cung $\widehat{BC}$ (h.2) thì $AF \perp BC$ và $\widehat{AMF} = 90^\circ \Rightarrow AM \le AF$, $AE \ge AH$.

Do vậy $ME = AM - AE \le AF - AH = FH \Rightarrow \dfrac{1}{ME} \ge \dfrac{1}{FH}$ (không đổi).

Dấu bằng xảy ra $\Leftrightarrow M \equiv F$.

Từ đó ta có được bài toán như sau:

### Bài 4
*Cho tam giác đều $ABC$ nội tiếp đường tròn $(O)$; $M$ là một điểm thuộc cung nhỏ $BC$. Các đoạn thẳng $MA$ và $BC$ cắt nhau tại $E$. Xác định vị trí của $M$ trên cung nhỏ $BC$ để $\dfrac{1}{MB} + \dfrac{1}{MC}$ đạt giá trị nhỏ nhất.*

Khi $M \equiv F$ thì $\dfrac{1}{MA}$ cũng đạt giá trị nhỏ nhất. Từ đó lại có thêm bài toán như sau:

### Bài 5
*Cho tam giác đều $ABC$ nội tiếp đường tròn $(O)$; $M$ là một điểm thuộc cung nhỏ $BC$. Các đoạn thẳng $MA$ và $BC$ cắt nhau tại $E$. Xác định vị trí của $M$ trên cung nhỏ $BC$ để $\dfrac{1}{MA} + \dfrac{1}{MB} + \dfrac{1}{MC}$ đạt giá trị nhỏ nhất.*

**Lưu ý.** Ta có kết quả sau (định lý sin trong tam giác): Trong tam giác $ABC$ có

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R. \qquad (*)$$

*Chứng minh.* (h.3) Vẽ đường kính $BD$ của đường tròn $(ABC)$ thì $\widehat{BAC} = \widehat{BDC}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/hinh-3.svg' | relative_url }}" alt="Hình 3 — Chứng minh định lý sin trong tam giác ABC">
  <figcaption>Hình 3</figcaption>
</figure>

Xét tam giác vuông $BCD$ có:

$$BD = \frac{BC}{\sin D} \Rightarrow 2R = \frac{a}{\sin A}.$$

Tương tự ta sẽ có:

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2R.$$

Từ các kết quả trên ta có bài toán hay sau:

### Bài 6
*Cho đường tròn $(O; R)$ với dây cung $AB$ cố định sao cho khoảng cách từ $O$ tới $AB$ bằng $\dfrac{R}{2}$. Gọi $H$ là trung điểm của $AB$, tia $HO$ cắt $(O; R)$ tại $C$. Trên cung nhỏ $AB$ lấy $M$ tùy ý (khác $A, B$). Đường thẳng qua $A$ và song song với $MB$ cắt $CM$ tại $I$. Dây cung $CM$ cắt dây cung $AB$ tại $K$.*

a) *So sánh góc $\widehat{AIM}$ với góc $\widehat{ACB}$.*  
b) *Chứng minh rằng $\dfrac{1}{MA} + \dfrac{1}{MB} = \dfrac{1}{MK}$.*  
c) *Gọi $R_1, R_2$ lần lượt là bán kính đường tròn ngoại tiếp $\triangle MAK$ và $\triangle MBK$. Hãy xác định vị trí của điểm $M$ trên cung nhỏ $\widehat{AB}$ để tích $R_1 \cdot R_2$ đạt giá trị lớn nhất.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/figures/hinh-4.svg' | relative_url }}" alt="Hình 4 — Minh họa Bài 6">
  <figcaption>Hình 4</figcaption>
</figure>

**Hướng dẫn.**  
a) $OH = \dfrac{1}{2}R$, hãy nhận xét quan hệ giữa dây và số đo cung căng dây (số đo cung $\widehat{AB}$ bằng $120^\circ$).  
b) (Cần chứng minh $\dfrac{MK}{MA} + \dfrac{MK}{MB} = 1$). Quy đồng mẫu số ở vế trái và chỉ ra các cặp tam giác đồng dạng ($\triangle MKA \backsim \triangle MBC$, $\triangle MKB \backsim \triangle MAC$).  
c) Ta tìm mối liên hệ của tổng $R_1 + R_2$ với các yếu tố không đổi của bài toán (dùng công thức $R = \dfrac{a}{2\sin A}$). Để ý hai tam giác $AMK, BMK$ có hai góc $\widehat{AMK}, \widehat{BMK}$ không đổi ($= 60^\circ$), tổng hai cạnh đối diện không đổi.

**Lời giải sơ lược.** (h.4)  
a) Ta có $\cos\widehat{AOH} = \dfrac{OH}{OA} = \dfrac{1}{2} \Rightarrow \widehat{AOH} = 60^\circ \Rightarrow \widehat{AOB} = 120^\circ \Rightarrow \text{sđ}\;\widehat{AB} = 120^\circ \Rightarrow \widehat{ACB} = 60^\circ$.  
Vậy $\triangle ABC$ đều $\Rightarrow \widehat{ACB} = 60^\circ$; $AI \parallel MB \Rightarrow \widehat{AIM} = \widehat{CMB} = \widehat{CAB} = 60^\circ$. Vậy $\widehat{AIM} = \widehat{ACB}$.

b) Tam giác $AIM$ đều $\Rightarrow AM = MI$.  
$\triangle AIC = \triangle AMB$ (c.g.c) $\Rightarrow CI = MB$.  
Mặt khác $\triangle MKA \backsim \triangle MBC \Rightarrow \dfrac{MK}{MA} = \dfrac{MB}{MC}$; $\triangle MKB \backsim \triangle MAC \Rightarrow \dfrac{MK}{MB} = \dfrac{MA}{MC}$.  
Vậy:

$$\frac{MK}{MA} + \frac{MK}{MB} = \frac{MB}{MC} + \frac{MA}{MC} = \frac{MB + MA}{MC} = 1.$$

c) Trong $\triangle AKM$: $R_1 = \dfrac{AK}{2\sin\widehat{AMK}} = \dfrac{AK}{2\sin 60^\circ} = \dfrac{AK}{\sqrt{3}}$.  
Trong $\triangle BKM$: $R_2 = \dfrac{BK}{2\sin\widehat{BMK}} = \dfrac{BK}{2\sin 60^\circ} = \dfrac{BK}{\sqrt{3}}$.  
Áp dụng BĐT Cauchy cho $2$ số không âm $R_1, R_2$ có:

$$\sqrt{R_1 R_2} \le \frac{R_1 + R_2}{2} = \frac{AK + BK}{2\sqrt{3}} = \frac{\sqrt{3}R}{2\sqrt{3}} = \frac{R}{2}.$$

Vậy $\max R_1 R_2 = \dfrac{R^2}{4}$, khi $M$ là điểm chính giữa của cung $\widehat{AB}$.

*Rất mong các bạn tìm kiếm thêm những bài toán mới quanh bài toán xuất phát ban đầu (Bài toán 20 – Sách Bài tập Toán 9, Tập 2, NXBGD Việt Nam).*
