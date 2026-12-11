---
layout: thtt_article
title: "Cách nhìn một dạng toán quỹ tích trong không gian"
slug: "06-cach-nhin-mot-dang-toan-quy-tich-trong-khong-gian"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Hồ Quang Vinh (Nghệ An)"
issue: 230
month: "08"
year: 1996
magazine_pages: "12, 14"
pages: "12, 14"
lang: vi
permalink: /thtt/230/06-cach-nhin-mot-dang-toan-quy-tich-trong-khong-gian/
---

Bài viết trình bày một nhận xét hình học đơn giản nhưng rất hiệu quả giúp nhận diện và dự đoán nhanh lời giải cho một lớp bài toán quỹ tích không gian thường gặp trong các kì thi tuyển sinh Đại học, Cao đẳng.

## Cơ sở lý thuyết

Nhắc lại hai quỹ tích cơ bản:

1. **Quỹ tích cơ bản 1 (trong mặt phẳng):** Tập hợp các điểm $M$ nhìn đoạn $AB$ cố định dưới một góc vuông là đường tròn đường kính $AB$.
2. **Quỹ tích cơ bản 2 (trong không gian):** Tập hợp các điểm $M$ nhìn đoạn $AB$ cố định dưới một góc vuông là mặt cầu đường kính $AB$.
3. **Nhận xét 3:** Nếu điểm $M$ vừa nhìn đoạn $AB$ cố định dưới một góc vuông, vừa nằm trên mặt phẳng cố định $[P]$ đi qua $B$, thì $M$ thuộc **đường tròn đường kính $A_1B$** nằm trong $[P]$, với $A_1$ là hình chiếu vuông góc của $A$ lên mặt phẳng $[P]$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-09-quy-tich-nx3.svg' | relative_url }}" alt="Minh họa Nhận xét 3: hình chiếu A1 của A trên mặt phẳng P">
  <figcaption>Minh họa Nhận xét 3</figcaption>
</figure>

*Chứng minh.* Do $A$ và mặt phẳng $[P]$ cố định nên hình chiếu vuông góc $A_1$ của $A$ lên $[P]$ cố định. Mặt khác, vì $AA_1 \perp [P]$ nên $AA_1 \perp MB$. Kết hợp với giả thiết $AM \perp MB$, ta có:

$$\begin{cases} AA_1 \perp MB \\ AM \perp MB \end{cases} \implies MB \perp (AA_1M) \implies MB \perp MA_1.$$

Vậy $M$ thuộc $[P]$ và nhìn đoạn $A_1B$ cố định dưới một góc vuông, nên $M$ nằm trên đường tròn đường kính $A_1B$ trong mặt phẳng $[P]$.

## Các ví dụ áp dụng

### Ví dụ 1
Cho tứ diện $ABCD$ và $M$ là điểm di động trên đoạn $CD$. Dựng $AK \perp BM$ ($K \in BM$). Tìm quỹ tích điểm $K$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-10-quy-tich-vd1.svg' | relative_url }}" alt="Tứ diện ABCD với AK vuông góc BM và hình chiếu A1">
  <figcaption>Hình vẽ Ví dụ 1</figcaption>
</figure>

**Phân tích:** Điểm $K$ nhìn đoạn $AB$ cố định dưới một góc vuông đồng thời nằm trên mặt phẳng $[BCD]$ cố định. Theo Nhận xét 3, ta dự đoán $K$ chạy trên một phần đường tròn đường kính $A_1B$, với $AA_1 \perp [BCD]$.

**Lời giải.**

- **Phần thuận:** Dựng $AA_1 \perp [BCD]$. Ta có:
  $$\begin{cases} BK \perp AK \\ BK \perp AA_1\ (\text{vì } AA_1 \perp [BCD]) \end{cases} \implies BK \perp [AA_1K] \implies BK \perp A_1K.$$
  Do $A_1B$ cố định và $K \in [BCD]$, điểm $K$ thuộc đường tròn đường kính $A_1B$ trong mặt phẳng $[BCD]$.
- **Giới hạn:** Khi $M \equiv C$ thì $K \equiv K_1$ (với $AK_1 \perp BC$); khi $M \equiv D$ thì $K \equiv K_2$ (với $AK_2 \perp BD$). Khi $M$ chạy trên đoạn $CD$, $K$ chạy trên cung $\widehat{K_1K_2}$.
- **Phần đảo:** Lấy $K$ bất kì trên cung $\widehat{K_1K_2}$, nối $BK$ cắt $CD$ tại $M$. Vì $K$ thuộc đường tròn đường kính $A_1B$ nên $BK \perp KA_1$. Kết hợp với $AA_1 \perp BK$ suy ra $BK \perp [AA_1K] \implies BK \perp AK$, tức là $BM \perp AK$.
- **Kết luận:** Quỹ tích của $K$ là cung $\widehat{K_1K_2}$ của đường tròn đường kính $A_1B$ trong mặt phẳng $[BCD]$.

### Ví dụ 2
Cho hình lập phương $ABCD.A_1B_1C_1D_1$ tâm $O$, cạnh $a$. Điểm $M$ chuyển động trên đoạn $AB$. Tìm quỹ tích điểm $H$, chân đường vuông góc hạ từ $C$ xuống đường thẳng $MO$. *(Trích Đề số 103 câu V — Bộ đề thi tuyển sinh 1990)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-11-quy-tich-vd2.svg' | relative_url }}" alt="Hình lập phương ABCD.A1B1C1D1 tâm O với CH vuông góc MO">
  <figcaption>Hình vẽ Ví dụ 2</figcaption>
</figure>

**Phân tích:** Điểm $H$ luôn nhìn đoạn $OC$ cố định dưới một góc vuông, đồng thời nằm trên mặt phẳng $[ABC_1D_1]$ cố định. Theo Nhận xét 3, gọi $C'_1$ là hình chiếu của $C$ lên $[ABC_1D_1]$ (chính là giao điểm của $CB_1$ và $BC_1$), thì $H$ thuộc đường tròn đường kính $OC'_1$.

**Lời giải.**

- **Phần thuận:** Gọi $C'_1$ là giao điểm của $CB_1$ và $BC_1$ (tâm mặt bên $BCC_1B_1$). Do $AB \perp [BCC_1B_1] \Rightarrow AB \perp CC'_1$, mà $CC'_1 \perp BC_1$, nên $CC'_1 \perp [ABC_1D_1] \Rightarrow CC'_1 \perp OH$. Kết hợp với giả thiết $OH \perp CH$, ta được:
  $$OH \perp [CC'_1H] \implies OH \perp C'_1H.$$
  Vì $H \in [ABC_1D_1]$ và nhìn đoạn $OC'_1$ cố định dưới góc vuông nên $H$ thuộc đường tròn đường kính $OC'_1$.
- **Giới hạn:** Khi $M \equiv A$ thì $H \equiv H_1$ (với $CH_1 \perp AC_1$); khi $M \equiv B$ thì $H \equiv H_2$ (với $CH_2 \perp BD_1$). Vậy $H$ chỉ chạy trên cung $\widehat{H_1H_2}$ của đường tròn đường kính $OC'_1$.
- **Phần đảo:** Chứng minh tương tự Ví dụ 1.

### Ví dụ 3
Trong mặt phẳng $[P]$, cho điểm $O$ cố định, đường thẳng $(d)$ cố định không đi qua $O$, và một góc vuông $xOy$ quay quanh $O$ sao cho các cạnh $Ox, Oy$ cắt $(d)$ lần lượt tại $A$ và $B$. Trên đường thẳng vuông góc với $[P]$ tại $O$, lấy điểm $S$ cố định. Dựng $OE \perp SA$ và $OF \perp SB$. Tìm quỹ tích các điểm $E$ và $F$ khi góc vuông $xOy$ quay quanh $O$. *(Trích Đề số 136 — Bộ đề thi tuyển sinh 1990)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/230/figures/fig-12-quy-tich-vd3.svg' | relative_url }}" alt="Mặt phẳng P, đường thẳng d, SO vuông góc P và đường tròn đường kính SH">
  <figcaption>Hình vẽ Ví dụ 3</figcaption>
</figure>

**Lời giải (tìm quỹ tích điểm $E$; quỹ tích $F$ hoàn toàn tương tự).**

Dựng $OH \perp [SAB]$ (chính là mặt phẳng $[S; (d)]$ cố định), dễ thấy $H$ là điểm cố định (cụ thể, nếu $OI \perp (d)$ thì $H$ là chân đường cao từ $O$ xuống $SI$).

Vì $OH \perp [SAB] \Rightarrow OH \perp SE$. Kết hợp với giả thiết $OE \perp SE$, ta có:

$$SE \perp [OEH] \implies SE \perp EH.$$

Điểm $E$ nhìn đoạn $SH$ cố định dưới một góc vuông, đồng thời nằm trên mặt phẳng $[S; (d)]$ cố định, nên $E$ chạy trên **đường tròn đường kính $SH$** nằm trong mặt phẳng $[S; (d)]$, trừ hai điểm $S$ và $H$ (do $A, B$ hữu hạn trên $(d)$).

## Bài tập tự luyện

**Bài tập 1.** Cho tam giác đều $ABC$ và $S$ là điểm chuyển động trên đường thẳng $Ax$ vuông góc với mặt phẳng $[ABC]$. Dựng $CD \perp SB$, $BE \perp SC$.
a) Tìm quỹ tích các điểm $D$ và $E$.
b) Tìm quỹ tích trực tâm $H$ của tam giác $SBC$.

**Bài tập 2.** Cho tam giác đều $ABC$ cạnh $a$ cố định và hai tia $Bx, Cy$ vuông góc với mặt phẳng $[ABC]$, ở cùng một phía đối với mặt phẳng ấy. Hai điểm $M, N$ chuyển động trên $Bx$ và $Cy$ sao cho $BM + CN = 2k$ ($k$ cho trước).
a) Chứng minh mặt phẳng $[AMN]$ luôn đi qua một đường thẳng cố định.
b) Gọi $O$ là trung điểm $BC$. Dựng $OH \perp MN$. Tìm quỹ tích điểm $H$.
