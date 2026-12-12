---
layout: thtt_article
title: "Lời giải Câu b Bài toán 6 trong kì thi chọn học sinh giỏi Quốc gia năm học 2012 – 2013"
slug: "09-loi-giai-cau-b-bai-toan-6-hsg-quoc-gia-2012-2013"
section: "Bạn đọc tìm tòi"
author: "Nguyễn Minh Hà (GV THPT chuyên ĐHSP Hà Nội)"
issue: 437
month: "11"
year: 2013
magazine_pages: "13–14"
pages: "13–14"
lang: vi
permalink: /thtt/437/09-loi-giai-cau-b-bai-toan-6-hsg-quoc-gia-2012-2013/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Trong kì thi chọn học sinh giỏi Quốc gia THPT năm học 2012 – 2013, ngày thứ hai có một bài toán hình học với nội dung như sau:

**Bài toán 6.** *Cho tam giác $ABC$ nhọn nội tiếp đường tròn $(O)$ và $D$ là một điểm thuộc cung $\widehat{BC}$ không chứa $A$ của $(O)$. Đường thẳng bất kì $\Delta$ đi qua trực tâm $H$ của tam giác $ABC$ và theo thứ tự cắt đường tròn ngoại tiếp của tam giác $ABH$ và tam giác $ACH$ tại $M$ và $N$ ($M \neq H,\; N \neq H$).*

*a) Hãy xác định vị trí của $\Delta$ sao cho tam giác $AMN$ có diện tích lớn nhất.*

*b) Kí hiệu $d_1$ là đường thẳng đi qua $M$ và vuông góc với $DB$, $d_2$ là đường thẳng đi qua $N$ và vuông góc với $DC$. Chứng minh rằng giao điểm của $d_1$ và $d_2$ luôn chạy trên một đường tròn cố định.*

Thể theo nguyện vọng của một số thầy cô giáo và các em học sinh chuyên toán, trong bài báo này chúng tôi xin trình bày lời giải câu b của bài toán trên.

**Lời giải.** Trước hết ta cần có bốn bổ đề.

**Bổ đề 1.** Cho đường tròn $(O)$ và hai điểm $A, B$ thuộc $(O)$. Khi đó

$$(O) = \left\{M : (MA, MB) \equiv \frac{1}{2}(\overrightarrow{OA}, \overrightarrow{OB}) \pmod{\pi}\right\}.$$

**Bổ đề 2.** Cho tam giác $ABC$, nội tiếp đường tròn $(O)$. Khi đó

$$(O) = \left\{M : (MA, MB) \equiv (CA, CB) \pmod{\pi}\right\}.$$

**Bổ đề 3.** Nếu $H$ là trực tâm của tam giác không vuông $ABC$ thì:
1) Đường tròn ngoại tiếp các tam giác $ABC, HBC$ là ảnh đối xứng của nhau qua đường thẳng $BC$.
2) Đường tròn ngoại tiếp các tam giác $ABH, ACH$ là ảnh đối xứng của nhau qua đường thẳng $AH$.

**Bổ đề 4.** Cho hai đường tròn $(O_1), (O_2)$ cắt nhau tại $A, B$. Hai điểm $M, N$ theo thứ tự thuộc $(O_1), (O_2)$ sao cho $B$ thuộc $MN$. Khi đó các tam giác $AMN, AO_1O_2$ đồng dạng cùng hướng.

Với sự hiểu biết về khái niệm hướng như chúng ta đang hiểu, chỉ có thể công nhận chứ không thể chứng minh được các bổ đề 1, 2, 4. Bổ đề 3 khá quen thuộc, xin không trình bày cách chứng minh ở đây.

**Trở lại giải câu b bài toán 6.**

Dựng các hình bình hành $ADBK, ADCL$ (hình vẽ). Gọi $O_1, O_2$ theo thứ tự là tâm đường tròn ngoại tiếp các tam giác $ABH, ACH$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/437/figures/fig-09-bai-6.svg' | relative_url }}" alt="Hình vẽ Bài toán 6 — HSG Quốc gia 2012–2013">
</figure>

Ta thấy

$$\begin{aligned}
(MA, MN) &\equiv (MA, MH) \pmod{\pi} \\
&\equiv \frac{1}{2}(\overrightarrow{O_1A}, \overrightarrow{O_1H}) \pmod{\pi} \quad (\text{theo bổ đề 1}) \\
&\equiv -\frac{1}{2}(\overrightarrow{O_2H}, \overrightarrow{O_2A}) \pmod{\pi} \quad (\text{theo bổ đề 3}) \\
&\equiv -(NH, NA) \pmod{\pi} \quad (\text{theo bổ đề 1}).
\end{aligned}$$

Do đó $\triangle AMN$ cân tại $A$. Vậy $AM = AN$ $(1)$.

Gọi $P$ là giao điểm của $d_1$ và $d_2$. Ta thấy

$$\begin{aligned}
(PM, PN) &\equiv (DB, DC) \pmod{\pi} \quad (\text{vì } PM \perp DB;\; PN \perp DC) \\
&\equiv (AB, AC) \pmod{\pi} \quad (\text{theo bổ đề 2}) \\
&\equiv (AB, AO) + (AO, AC) \pmod{\pi} \\
&\equiv \frac{1}{2}(\overrightarrow{AO_1}, \overrightarrow{AO}) + \frac{1}{2}(\overrightarrow{AO}, \overrightarrow{AO_2}) \pmod{\pi} \quad (\text{theo bổ đề 3}) \\
&\equiv \frac{1}{2}(\overrightarrow{AO_1}, \overrightarrow{AO_2}) \pmod{\pi} \\
&\equiv \frac{1}{2}(\overrightarrow{AM}, \overrightarrow{AN}) \pmod{\pi} \quad (\text{theo bổ đề 4}). \tag{2}
\end{aligned}$$

Từ (1) và (2), theo bổ đề 1, suy ra $A$ là tâm đường tròn ngoại tiếp tam giác $MNP$.

Kết hợp với $MP \perp DB,\; DB \parallel AK$, suy ra $AK$ là đường trung trực của đoạn thẳng $MP$. Vậy $P = \text{Đ}_{AK}(M)$.

Kết hợp với $M \in (O_1)$, ta thấy $P$ chạy trên đường tròn cố định $\text{Đ}_{AK}((O_1))$.

### Chú ý
- Ta thấy $(KA, KB) \equiv (DB, DA) \pmod{\pi}$ (vì $KA \parallel DB;\; KB \parallel DA$) $\equiv (CB, CA) \pmod{\pi}$ (theo bổ đề 2) $\equiv (HA, HB) \pmod{\pi}$ (vì $CB \perp HA;\; CA \perp HB$). Do đó $K \in (O_1)$.

  Suy ra $P$ chạy trên đường tròn cố định $\text{Đ}_{AK}((O_1))$ và $K \in \text{Đ}_{AK}((O_1))$. Tương tự $P$ chạy trên đường tròn cố định $\text{Đ}_{AL}((O_2))$ và $L \in \text{Đ}_{AL}((O_2))$.

  Vậy các đường tròn cố định $\text{Đ}_{AK}((O_1)),\; \text{Đ}_{AL}((O_2))$ chính là đường tròn ngoại tiếp tam giác $AKL$, đường tròn $(O_3)$ (xem hình vẽ).
- Trong bài toán 6, các giả thiết tam giác $ABC$ nhọn và $D$ là một điểm thuộc cung $\widehat{BC}$ không chứa $A$ của đường tròn $(O)$ có thể thay bằng các giả thiết tam giác $ABC$ không vuông và $D$ thuộc đường tròn $(O)$ ($D$ khác $A, B, C$).
