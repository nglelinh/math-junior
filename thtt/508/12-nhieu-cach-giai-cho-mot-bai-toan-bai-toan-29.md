---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán – Bài toán 29"
issue: 508
section: "Nhiều cách giải cho một bài toán"
author: "Lê Thế Thông – Lê Mai"
pages: "43-45"
permalink: /thtt/508/nhieu-cach-giai-cho-mot-bai-toan-bai-toan-29/
---

<figure class="thtt-fig thtt-header">
  <img src="{{ '/public/thtt/508/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán" />
</figure>

## Bài toán 29

Cho khối chóp tứ giác $S.ABCD$ có đáy $ABCD$ là hình bình hành. Một mặt phẳng cắt các đoạn thẳng $SA, SB, SC, SD$ lần lượt tại bốn điểm $A', B', C', D'$ khác $S$. Chứng minh rằng:
$$\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/508/figures/hinh-32-nhieu-cach-giai-29.svg' | relative_url }}" alt="Khối chóp S.ABCD bị cắt bởi mặt phẳng (A'B'C'D')" />
  <figcaption>Hình chóp $S.ABCD$ đáy hình bình hành và thiết diện $A'B'C'D'$.</figcaption>
</figure>

**Lời giải.** Gọi $I = A'C' \cap B'D'$ và $O = AC \cap BD$.

### Định hướng 1: Dùng tỉ số diện tích và tỉ số thể tích

**Cách 1 (Sử dụng tỉ số diện tích).** Ta có:
$$\frac{SA'}{SA} + \frac{SC'}{SC} = \frac{S_{\triangle SIA'}}{S_{\triangle SIA}} + \frac{S_{\triangle SIC'}}{S_{\triangle SIC}} = \frac{S_{\triangle SIA'} + S_{\triangle SIC'}}{S_{\triangle SIA}} = \frac{S_{\triangle SA'C'}}{\frac{SI}{SO}S_{\triangle SOA}} = \frac{2SO}{SI} \cdot \frac{S_{\triangle SA'C'}}{S_{\triangle SAC}} = \frac{2SO}{SI} \cdot \frac{SA' \cdot SC'}{SA \cdot SC}.$$
Chia hai vế cho $\frac{SA' \cdot SC'}{SA \cdot SC}$, ta thu được:
$$\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{2SO}{SI}.$$
Chứng minh tương tự cho mặt phẳng $(SBD)$:
$$\frac{SB}{SB'} + \frac{SD}{SD'} = \frac{2SO}{SI}.$$
Từ đó suy ra $\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'}$.

**Cách 2 (Sử dụng tỉ số thể tích).** Nhắc lại **Bổ đề 1:** Cho khối chóp tam giác $S.ABC$, lấy $A' \in SA, B' \in SB, C' \in SC$ khác $S$, khi đó:
$$\frac{V_{S.A'B'C'}}{V_{S.ABC}} = \frac{SA'}{SA} \cdot \frac{SB'}{SB} \cdot \frac{SC'}{SC}.$$
Áp dụng bổ đề 1 cho các khối chóp $S.ABD$ và $S.CBD$ (có thể tích bằng nhau và bằng $\frac{1}{2}V_{S.ABCD}$):
$$\frac{V_{S.A'B'D'}}{V_{S.ABD}} = \frac{SA'}{SA}\cdot\frac{SB'}{SB}\cdot\frac{SD'}{SD}, \qquad \frac{V_{S.C'B'D'}}{V_{S.CBD}} = \frac{SC'}{SC}\cdot\frac{SB'}{SB}\cdot\frac{SD'}{SD}.$$
Cộng hai đẳng thức trên:
$$\frac{2V_{S.A'B'C'D'}}{V_{S.ABCD}} = \frac{SB'}{SB}\cdot\frac{SD'}{SD}\left(\frac{SA'}{SA} + \frac{SC'}{SC}\right).$$
Tương tự khi chia theo mặt phẳng $(SAC)$:
$$\frac{2V_{S.A'B'C'D'}}{V_{S.ABCD}} = \frac{SA'}{SA}\cdot\frac{SC'}{SC}\left(\frac{SB'}{SB} + \frac{SD'}{SD}\right).$$
Cân bằng hai biểu thức và chia cả hai vế cho $\frac{SA' \cdot SB' \cdot SC' \cdot SD'}{SA \cdot SB \cdot SC \cdot SD}$, ta thu được đpcm.

### Định hướng 2: Dùng tỉ số đồng dạng và định lý Menelaus

**Cách 3 (Sử dụng tỉ số đồng dạng).**
- *Trường hợp 1:* $A'C' \parallel AC$ và $B'D' \parallel BD$. Dễ thấy $\frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'} = \frac{2SO}{SI}$.
- *Trường hợp 2:* $A'C' \nparallel AC$ (giả sử $\frac{SA'}{SA} < \frac{SC'}{SC}$) và $B'D' \nparallel BD$ ($\frac{SB'}{SB} < \frac{SD'}{SD}$).
  Qua $A'$ kẻ đường thẳng song song $AC$ cắt $SC$ tại $A''$; qua $O$ kẻ đường thẳng song song $A'C'$ cắt $SC$ tại $C''$. Ta có $\frac{SA''}{SC} = \frac{SA'}{SA}$, suy ra:
  $$\frac{A''C'}{SC'} = 1 - \frac{SA''}{SC'} = 1 - \frac{SC \cdot SA'}{SC' \cdot SA} = \frac{SC' \cdot SA - SC \cdot SA'}{SC' \cdot SA}. \tag{1}$$
  Mặt khác $\triangle A'C'A'' \sim \triangle OC''C$ nên:
  $$\frac{C'A''}{C''C} = \frac{A'A''}{OC} = \frac{2A'A''}{AC} = \frac{2SA'}{SA} \implies A''C' = \frac{2SA' \cdot C''C}{SA}. \tag{2}$$
  Từ $(1)$ và $(2)$ rút ra $\frac{CC''}{SC'} = \frac{SC' \cdot SA - SC \cdot SA'}{2SC' \cdot SA'}$. Do đó:
  $$\frac{SO}{SI} = \frac{SC''}{SC'} = \frac{SC}{SC'} + \frac{CC''}{SC'} = \frac{SC' \cdot SA + SC \cdot SA'}{2SC' \cdot SA'} = \frac{1}{2}\left(\frac{SA}{SA'} + \frac{SC}{SC'}\right). \tag{3}$$
  Tương tự $\frac{SO}{SI} = \frac{1}{2}\left(\frac{SB}{SB'} + \frac{SD}{SD'}\right)$ (4). Từ $(3)$ và $(4)$ suy ra đpcm. Các trường hợp dấu ngược lại chứng minh tương tự.

**Cách 4 (Sử dụng định lý Menelaus).**
- *Trường hợp 1:* $A'C' \parallel AC$ và $B'D' \parallel BD$ tương tự Cách 3.
- *Trường hợp 2:* $A'C'$ cắt $AC$ tại $H$ (với $\frac{SA'}{SA} > \frac{SC'}{SC}$) và $B'D' \nparallel BD$. Áp dụng định lý Menelaus ta có:
  $$\frac{IS}{IO} \cdot \frac{A'A}{A'S} \cdot \frac{HO}{HA} = 1, \qquad \frac{SC'}{C'C} \cdot \frac{A'A}{A'S} \cdot \frac{HC}{HA} = 1.$$
  Suy ra $\frac{HC}{HA} = \frac{C'C}{SC'}\cdot\frac{A'S}{A'A}$ và $\frac{HO}{HA} = \frac{IO}{IS}\cdot\frac{A'S}{A'A}$, kéo theo:
  $$\frac{AC}{HA} = \frac{C'C}{SC'}\cdot\frac{A'S}{A'A} - 1, \qquad \frac{AO}{HA} = \frac{IO}{IS}\cdot\frac{A'S}{A'A} - 1.$$
  Vì $AC = 2AO$, ta có $2\left(\frac{IO}{IS}\cdot\frac{A'S}{A'A} - 1\right) = \frac{C'C}{SC'}\cdot\frac{A'S}{A'A} - 1$, dẫn đến:
  $$\frac{IO}{IS} = \frac{SA' \cdot C'C + SC' \cdot AA'}{2SC' \cdot SA'} = \frac{1}{2}\left(\frac{C'C}{SC'} + \frac{AA'}{SA'}\right).$$
  Tương tự $\frac{IO}{IS} = \frac{1}{2}\left(\frac{B'B}{SB'} + \frac{D'D}{SD'}\right)$. Cộng $2$ vào hai vế của đẳng thức thu được:
  $$\frac{C'C}{SC'} + 1 + \frac{AA'}{SA'} + 1 = \frac{B'B}{SB'} + 1 + \frac{D'D}{SD'} + 1 \iff \frac{SA}{SA'} + \frac{SC}{SC'} = \frac{SB}{SB'} + \frac{SD}{SD'}.$$

### Định hướng 3: Dùng điều kiện đồng phẳng và thẳng hàng của vectơ

**Cách 5 (Sử dụng điều kiện đồng phẳng).**
*Bổ đề 2.* Nếu $\overrightarrow{SA} = x\overrightarrow{SB} + y\overrightarrow{SC} + z\overrightarrow{SD}$ với mọi $S$ và bốn điểm $A, B, C, D$ đồng phẳng (không đồng phẳng với $S$) thì $x + y + z = 1$.

*Chứng minh.* Do $\overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{AD}$ đồng phẳng nên tồn tại $m, n$ sao cho $\overrightarrow{AB} = m\overrightarrow{AC} + n\overrightarrow{AD}$. Chèn điểm $S$ ta được $(m + n - 1)\overrightarrow{SA} = -\overrightarrow{SB} + m\overrightarrow{SC} + n\overrightarrow{SD}$. Nếu $m + n - 1 = 0$ thì $S, B, C, D$ đồng phẳng (mâu thuẫn), nên $m + n - 1 \neq 0$, và chia cho $m + n - 1$ ta thu được $x + y + z = \frac{-1 + m + n}{m + n - 1} = 1$.

*Áp dụng:* Vì $ABCD$ là hình bình hành nên $\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{AD}$, suy ra $\overrightarrow{SA} = \overrightarrow{SB} - \overrightarrow{SC} + \overrightarrow{SD}$. Biểu diễn qua các vectơ trên $SA', SB', SC', SD'$:
$$\frac{SA}{SA'}\overrightarrow{SA'} = \frac{SB}{SB'}\overrightarrow{SB'} - \frac{SC}{SC'}\overrightarrow{SC'} + \frac{SD}{SD'}\overrightarrow{SD'}.$$
Áp dụng Bổ đề 2 cho bốn điểm đồng phẳng $A', B', C', D'$, ta có $\frac{SA}{SA'} = \frac{SB}{SB'} - \frac{SC}{SC'} + \frac{SD}{SD'}$, tức đpcm.

**Cách 6 (Sử dụng điều kiện thẳng hàng).**
*Bổ đề 3.* Nếu $\overrightarrow{SA} = x\overrightarrow{SB} + y\overrightarrow{SC}$ với $A, B, C$ thẳng hàng ($S \notin BC$) thì $x + y = 1$. (Chứng minh tương tự Bổ đề 2 từ $\overrightarrow{AB} = k\overrightarrow{AC}$.)

*Áp dụng:* Từ $2\overrightarrow{SO} = \overrightarrow{SA} + \overrightarrow{SC}$, ta viết lại thành:
$$\frac{2SO}{SI}\overrightarrow{SI} = \frac{SA}{SA'}\overrightarrow{SA'} + \frac{SC}{SC'}\overrightarrow{SC'}.$$
Vì $I, A', C'$ thẳng hàng nên theo Bổ đề 3: $\frac{2SO}{SI} = \frac{SA}{SA'} + \frac{SC}{SC'}$. Tương tự $\frac{2SO}{SI} = \frac{SB}{SB'} + \frac{SD}{SD'}$, suy ra đpcm.

*Lê Thế Thông (GV THPT Lê Quảng Chí, TX. Kỳ Anh, Hà Tĩnh)*

*Nhận xét.* Ngoài 6 cách giải của tác giả Lê Thế Thông, Tòa soạn còn nhận được các lời giải tương tự của Nguyễn Văn Bản (Điện Biên), Trương Quang An (Quảng Ngãi), Nguyễn Anh Vũ (Bình Định). — *Lê Mai (Hà Nội)*

---

### Mời bạn đọc giải Bài toán 31

*(Gửi lời giải về Tòa soạn TH&TT trước ngày 30/11/2019.)*

**Bài toán 31.** Giải phương trình:
$$\sqrt{3 + \sqrt{3 + x}} = x.$$

*Nguyễn Duy Thái (GV THPT Nam Hồng, TX. Hồng Lĩnh, Hà Tĩnh)*
