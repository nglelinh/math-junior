---
layout: thtt_article
title: "Về một tính chất thú vị của hình vuông"
slug: "01-ve-mot-tinh-chat-thu-vi-cua-hinh-vuong"
section: "Dành cho các bạn Trung học cơ sở"
author: "Lê Quốc Hán (Nghệ An)"
issue: 233
month: "11"
year: 1996
magazine_pages: "1, 7"
pages: "1, 7"
lang: vi
permalink: /thtt/233/01-ve-mot-tinh-chat-thu-vi-cua-hinh-vuong/
---

Trong sách giáo khoa hình học lớp 8 đã nêu lên các tính chất cơ bản của hình vuông. Trong bài báo này, chúng tôi xin nêu thêm một tính chất khác của hình vuông và các ứng dụng phong phú của nó.

### Bài toán 1

Cho hình vuông $ABCD$ và các điểm $M, N, P, Q$ tương ứng trên các đường thẳng $AB, BC, CD, DA$. Chứng minh rằng: $MP = NQ$ khi và chỉ khi $MP \perp NQ$.

**Giải.** Để chứng minh ta kẻ $MH \parallel AD$, $NK \parallel AB$ rồi chứng minh hai tam giác vuông $MHP$ và $NKQ$ bằng nhau (xem Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-01-hinh-vuong-1.svg' | relative_url }}" alt="Hình 1 — Hình vuông ABCD với MP vuông góc và bằng NQ">
  <figcaption>Hình 1</figcaption>
</figure>

Bây giờ, ta hãy áp dụng kết quả của Bài toán 1 để giải các bài toán sau:

### Bài toán 2

Cho hình vuông $ABCD$ cạnh bằng $a$ và một điểm $M$ chuyển động trên cạnh $BC$. Phân giác của góc $DAM$ cắt $CD$ tại $N$. Chứng minh $AN \le 2 \cdot MN$. Đẳng thức xảy ra khi nào?

**Giải.** Đường thẳng kẻ từ $M$ vuông góc với $AN$ cắt $AN$ tại $H$ và cắt đường thẳng $AD$ tại $I$ (xem Hình 2). Vì $\widehat{DAN} = \widehat{NAM}$ nên:
$$NH = HI = \frac{1}{2} MI \quad \text{(và } MH = HI = \frac{1}{2} MI\text{)}.$$

*(Chú thích: trong bản in gốc ghi nhầm là $NH = HI = \frac{1}{2}AN$; theo tính chất đường cao đồng thời là phân giác trong $\triangle AMI$ cân tại $A$, ta có $HM = HI = \frac{1}{2}MI$.)*

Theo Bài toán 1, từ $AN \perp MI$, ta có:
$$AN = MI = 2MH \ge 2 \cdot MN.$$

Đẳng thức xảy ra khi và chỉ khi $H \equiv N \Leftrightarrow CM = \dfrac{a}{4}$ ($\Rightarrow DN = \dfrac{a}{2}$). Bạn đọc hãy chứng minh kết quả này (dựa vào sự đồng dạng của các tam giác $ADN, NCM$ và $ANM$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-01-hinh-vuong-2.svg' | relative_url }}" alt="Hình 2 — Hình vuông ABCD, phân giác AN và đường thẳng MI vuông góc AN">
  <figcaption>Hình 2</figcaption>
</figure>

### Bài toán 3

Dựng hình vuông $ABCD$ biết vị trí tâm $O$ của hình vuông và vị trí hai điểm $M, N$ theo thứ tự nằm trên hai cạnh $AB$ và $BC$.

**Giải.** Gọi $P$ là điểm đối xứng của $M$ qua $O$ thì $P$ thuộc cạnh $CD$. Từ $N$ kẻ $NH \perp MP$ và lấy trên đường thẳng $NH$ một điểm $Q$ sao cho $NQ = MP$ thì $Q$ thuộc cạnh $AD$ (xem Hình 3).

Gọi $E$ là điểm đối xứng của $Q$ qua $O$ và $I$ là chân đường vuông góc hạ từ $O$ xuống $EN$. Lấy $B$ và $C$ trên đường thẳng $EN$ sao cho $IB = IC = IO$. Lấy $A$ và $D$ đối xứng với $C$ và $B$ qua $O$ thì $ABCD$ là hình vuông phải dựng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-01-hinh-vuong-3.svg' | relative_url }}" alt="Hình 3 — Dựng hình vuông ABCD biết tâm O và hai điểm M, N trên AB, BC">
  <figcaption>Hình 3</figcaption>
</figure>

Kết quả sau đây là sự tổng quát hóa của Bài toán 1.

### Bài toán 1'

Cho hình chữ nhật $ABCD$ có $AB = a$, $BC = b$ và các điểm $M, N, P, Q$ nằm trên các đường thẳng $AB, BC, CD, DA$. Chứng minh $MP \perp NQ$ khi và chỉ khi $\dfrac{MP}{NQ} = \dfrac{b}{a}$.

Chứng minh Bài toán 1' tương tự như cách chứng minh Bài toán 1, xin dành cho bạn đọc.

### Bài toán 4

Cho tứ giác $ABCD$. Dựng hình chữ nhật $MNPQ$ ngoại tiếp tứ giác $ABCD$ đó, biết tỷ số của hai cạnh kề nhau bằng $k$ ($k$ là số dương cho trước).

**Giải.** Giả sử $A, B, C, D$ theo thứ tự nằm trên các cạnh $MN, NP, PQ, QM$ (xem Hình 4) và $\dfrac{MN}{NP} = k$. Kẻ $AH \perp DB$, $AH$ kéo dài cắt $PQ$ tại $E$ thì theo kết quả Bài toán 1', ta có:
$$\frac{AE}{DB} = \frac{NP}{MN} = \frac{1}{k}$$
nên $E$ hoàn toàn xác định, từ đó xác định được các đỉnh của hình chữ nhật $MNPQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/233/figures/fig-01-hinh-vuong-4.svg' | relative_url }}" alt="Hình 4 — Dựng hình chữ nhật MNPQ ngoại tiếp tứ giác ABCD">
  <figcaption>Hình 4</figcaption>
</figure>

---

### Bài tập áp dụng

Bây giờ, các bạn hãy dùng các kết quả trên để giải các bài tập sau:

1. **Bài tập 1:** Cho hình vuông $ABCD$ cạnh bằng $a$. Gọi $M, N, P, Q$ là trung điểm của các cạnh $AB, BC, CD, DA$. Các đường thẳng $AN, BP, CQ, DM$ cắt nhau tạo thành tứ giác $EFGH$. Chứng minh rằng:
   1. $EFGH$ là hình vuông.
   2. $S_{EFGH} = \dfrac{a^2}{5}$.
2. **Bài toán 2:** Dựng hình vuông $ABCD$ biết vị trí đỉnh $A$ và vị trí trung điểm $N$ của cạnh $BC$.
3. **Bài toán 3:** Dựng hình vuông $ABCD$ biết vị trí tâm $O$ và hai điểm $M, N$ nằm trên hai cạnh đối diện của hình vuông.
4. **Bài toán 4:** Dựng hình vuông ngoại tiếp một tứ giác cho trước *(Đề thi vào chuyên toán ĐHTH và ĐHSP, 1972)*.
5. **Bài toán 5:** Cho hình chữ nhật $ABCD$ và một điểm $M$ chuyển động trên cạnh $BC$. Phân giác $\widehat{DAM}$ cắt cạnh $CD$ tại $N$. Xác định vị trí $M$ để tỷ số $\dfrac{AN}{NM}$ đạt giá trị nhỏ nhất.
