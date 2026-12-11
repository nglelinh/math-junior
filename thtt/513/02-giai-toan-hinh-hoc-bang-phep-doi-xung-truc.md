---
layout: thtt_article
title: "Giải toán hình học bằng phép đối xứng trục"
slug: "02-giai-toan-hinh-hoc-bang-phep-doi-xung-truc"
section: "Dành cho Trung học cơ sở"
author: "Vũ Đình Hoàng (Hà Nội)"
issue: 513
month: 3
year: 2020
magazine_pages: "4–6"
lang: vi
permalink: /thtt/513/02-giai-toan-hinh-hoc-bang-phep-doi-xung-truc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/photos/sec-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trước hết chúng ta hãy nhắc lại (vắn tắt) một số kiến thức về phép đối xứng trục trong mặt phẳng.

## 1. Định nghĩa

Trên mặt phẳng cho đường thẳng $\Delta$ và điểm $M$. Phép biến hình biến điểm $M$ thành điểm $M'$ thỏa mãn:

- Nếu $M \notin \Delta$ thì $\Delta$ là đường trung trực của $MM'$.
- Nếu $M \in \Delta$ thì $M' \equiv M$,

gọi là phép đối xứng trục $\Delta$, ký hiệu $D_\Delta$.

## 2. Tính chất

Phép đối xứng trục có đầy đủ các tính chất của phép dời hình.

## 3. Ứng dụng

### Bài toán 1
*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$, đường cao $AH$, đường phân giác $AD$. Chứng minh rằng $AD$ là tia phân giác của góc $\widehat{HAO}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1: Tam giác ABC nội tiếp đường tròn (O), đường cao AH, phân giác AD, đường kính AK">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.**

a) Xét góc $B$ nhọn: Ta cần chứng minh rằng $\widehat{BAH} = \widehat{OAC} \quad (1)$. Xét phép đối xứng trục $AD$ (Hình 1). Dễ thấy tia $AB$ biến thành tia $AC$, tia $AH$ nằm giữa hai tia $AB$ và $AD$ biến thành tia $AK$ ($K \in (O)$) nằm giữa hai tia $AC$ và $AD$. Hệ thức $(1)$ được thỏa mãn nếu $AK$ là đường kính $(O)$. Thật vậy,
$$\widehat{BAH} = \widehat{CAK} \implies \widehat{BAH} + \widehat{ABH} = \widehat{CAK} + \widehat{AKC} = 90^\circ$$
(vì $\widehat{ABH} = \widehat{AKC}$) suy ra $\widehat{ACK} = 90^\circ \implies AK$ là đường kính của đường tròn $(O)$ (đpcm).

b) Xét góc $B$ tù: Ta làm tương tự.

Bài toán sau xin được viết lại theo ngôn ngữ thông thường.

### Bài toán 2 (IMO 1979)
*Cho hai đường tròn $(O)$ và $(O')$ cắt nhau tại $A$ là một trong các giao điểm của chúng. Hai điểm $M, N$ chuyển động lần lượt trên $(O)$ và $(O')$, xuất phát từ $A$ cùng một lúc theo cùng một chiều và mỗi điểm có vận tốc không đổi. Sau một vòng $M$ và $N$ trở về $A$ cùng một lúc. Chứng minh rằng có một điểm $P$ duy nhất sao cho dù ở thời điểm nào trong quá trình chuyển động thì $M$ và $N$ luôn cách đều $P$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2: Hai đường tròn (O) và (O') cắt nhau tại A và trục đối xứng Delta">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Gọi $\Delta$ là đường trung trực của đoạn thẳng $OO'$ (Hình 2). Qua phép đối xứng trục $\Delta$, điểm $O, A, M$ lần lượt biến thành các điểm $O', A', M'$ tương ứng nên $\widehat{MOA} = \widehat{M'O'A'} = \widehat{AO'N}$ và $OA = O'A'$, $OM = O'M'$
$$\implies \triangle O'A'N = \triangle O'AM' \text{ (c.g.c)} \implies A'N = AM' = A'M,$$
tức là $A'$ luôn cách đều $M$ và $N$ hay $A'$ chính là điểm $P$.

*Nhận xét.* Nhờ sử dụng đường trung trực $\Delta$ của đoạn thẳng $OO'$ làm trục đối xứng ta dễ dàng tìm được điểm $P$.

### Bài toán 3
*Trong hình vuông $ABCD$ lấy điểm $M$ sao cho $\widehat{MCD} = \widehat{MDC} = 15^\circ$. Chứng minh tam giác $MAB$ là tam giác đều.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3: Hình vuông ABCD và điểm M thỏa mãn góc MCD = góc MDC = 15 độ">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Xét phép đối xứng trục $AC$ (Hình 3), điểm $D$ biến thành điểm $B$, điểm $M$ biến thành điểm $M'$. Tam giác $MCD$ biến thành tam giác $M'CB$
$$\implies \widehat{MCM'} = 60^\circ \implies \triangle CMM' \text{ là tam giác đều} \implies M'M = M'C = M'B.$$
Do $\widehat{BM'C} = 150^\circ = \widehat{BM'M} \implies \triangle M'MB = \triangle M'CB$ (c.g.c) $\implies BM = BC$. Lại có $\triangle ADM = \triangle BCM$ (c.g.c) nên $AM = BM$. Do đó $AB = BM = AM$, suy ra $\triangle MAB$ đều.

### Bài toán 4
*Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Gọi độ dài các cạnh là $AB = a$, $BC = b$, $CD = c$, $DA = d$. Chứng minh rằng:*
$$\sqrt{(p - a)(p - b)(p - c)(p - d)} \le \frac{1}{2}(ac + bd) \quad (1)$$
*với $p = \dfrac{1}{2}(a + b + c + d)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4: Tứ giác nội tiếp ABCD và phép đối xứng qua trung trực AC">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Ta đã biết tứ giác $ABCD$ nội tiếp trong đường tròn thì có diện tích là:
$$S_{ABCD} = \sqrt{(p - a)(p - b)(p - c)(p - d)}$$
với $p = \dfrac{1}{2}(a + b + c + d)$. Vậy $(1) \iff S_{ABCD} \le \dfrac{1}{2}(ac + bd) \quad (2)$.

Gọi $\Delta$ là đường trung trực của đường chéo $AC$ (Hình 4). Xét phép đối xứng trục $\Delta$, điểm $A, D$ lần lượt biến thành các điểm $C$ và $E$, suy ra:
$$AE = CD, \quad AD = CE, \quad S_{ADC} = S_{AEC} \implies S_{ABCD} = S_{ABCE}.$$
Dễ thấy:
$$ac + bd = AB \cdot CD + BC \cdot AD = AB \cdot AE + BC \cdot CE \ge 2(S_{ABE} + S_{CBE}) = 2S_{ABCD}.$$
Dấu bằng xảy ra khi và chỉ khi:
$$\widehat{BAE} = \widehat{BCE} = 90^\circ \iff BE \text{ là đường kính của } (O),$$
khi đó $\widehat{BDE} = 90^\circ \implies BD \perp AC$ (vì $AC \parallel DE$) (Hình 4). Như vậy $(1)$ trở thành đẳng thức khi và chỉ khi tứ giác $ABCD$ nội tiếp và có hai đường chéo vuông góc với nhau.

### Bài toán 5
*Cho tam giác $ABC$ cân tại $A$ ($\widehat{A} = 20^\circ$). Trên cạnh $AC$ lấy điểm $M$ sao cho $AM = BC$. Tính số đo góc $\widehat{ABM}$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/513/figures/fig-02-h5.svg' | relative_url }}" alt="Hình 5: Tam giác ABC cân tại A có góc A = 20 độ và phép đối xứng qua trung trực AB">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Gọi $\Delta$ là đường trung trực của cạnh $AB$ (Hình 5). Xét phép đối xứng trục $\Delta$, điểm $A$ biến thành điểm $B$, điểm $M$ biến thành điểm $N$. Khi đó:
$$\widehat{MBA} = \widehat{NAB}, \quad MA = NB = BC \quad \text{và} \quad \widehat{MAB} = \widehat{NBA} = 20^\circ \implies \widehat{NBC} = 60^\circ \implies \triangle NBC \text{ là tam giác đều} \implies NB = NC.$$
Vậy $AN$ là trung trực của $BC$, suy ra $AN$ là phân giác trong góc $A$, tức là $\widehat{NAB} = \widehat{MBA} = 10^\circ$.

Phép đối xứng trục còn áp dụng để giải bài toán quỹ tích, dựng hình,... Xin hẹn gặp lại ở bài viết khác. Sau đây là một số bài tập để các bạn luyện tập thêm:

## Bài tập tự luyện

1. Cho tam giác $ABC$ và tam giác $A'B'C'$ cùng nội tiếp đường tròn tâm $O$ bằng nhau nhưng ngược hướng. Các cặp cạnh tương ứng của hai tam giác cắt nhau tại các điểm $M, N, I$. Chứng minh:
   - a) Các điểm $M, N, I$ cùng thuộc một đường thẳng gọi là $\Delta$.
   - b) Chứng minh rằng $\Delta$ luôn đi qua một điểm cố định.
2. Gọi $a, b, c$ là độ dài các cạnh và $S$ là diện tích của tam giác $ABC$. Chứng minh:
   $$a^2 + b^2 + c^2 \ge 4\sqrt{3}\,S.$$
3. $a, b, c$ là độ dài các cạnh và $S$ là diện tích của tam giác $ABC$. Chứng minh rằng:
   $$ab + bc + ca \ge 4\sqrt{3}\,S.$$
4. Chứng minh rằng nếu một ngũ giác có hai trục đối xứng thì ngũ giác đó là ngũ giác đều. Tổng quát đa giác $2n + 1$ cạnh có hai trục đối xứng thì đa giác đó là đa giác đều.
5. Cho tam giác $ABC$ cân tại $A$ ($\widehat{A} = 20^\circ$). Điểm $D$ trên cạnh $AC$, điểm $E$ trên cạnh $AB$ sao cho $\widehat{CBD} = 50^\circ$ và $\widehat{BCE} = 60^\circ$. Tính số đo góc $\widehat{CED}$.

> **Ghi chú trang 6:** Đầu trang 6 của tạp chí có đăng kèm hai bài thơ ngắn của bạn đọc: *Hai sáu tháng Ba (26/3)* của tác giả *Nguyễn Hữu Dự* (Hoàng Mai, Nghệ An) — bài thơ xướng kỷ niệm ngày thành lập Đoàn TNCS Hồ Chí Minh với đặc điểm mỗi câu đều có một từ láy, và *Năm Chuột nghĩ về nghề dạy học* của tác giả *Nguyễn Duy Nam* (Hoàng Mai, Nghệ An) — bài thơ họa Xuân Canh Tý 2020 ca ngợi tình yêu nghề dạy học cùng hình ảnh toán học như đạo hàm, ma trận.
