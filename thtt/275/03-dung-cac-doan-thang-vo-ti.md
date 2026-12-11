---
layout: thtt_article
title: "Dựng các đoạn thẳng vô tỉ"
slug: "03-dung-cac-doan-thang-vo-ti"
section: "Dành cho Trung học cơ sở"
author: "Phạm Hùng (Hà Nội)"
issue: 275
month: "05"
year: 2000
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/275/03-dung-cac-doan-thang-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

## I. Kiến thức cơ sở

Trong các sách giáo khoa Hình học 8–9, đã trình bày các kiến thức sau:

1. *Dựng đoạn thẳng tỉ lệ:* Cho trước một đoạn thẳng $a$, hãy dựng đoạn thẳng $x$ sao cho $x = ak$ với $k$ là số hữu tỉ dương, khác không cho trước.
2. *Dựng đoạn trung bình nhân:* Cho trước hai đoạn thẳng $a, b$ hãy dựng đoạn thẳng $x$ sao cho $x = \sqrt{ab}$.
3. *Dựng đoạn thẳng Pitago:* Cho trước hai đoạn thẳng $a, b$ hãy dựng các đoạn thẳng $x, y$ sao cho $x^2 = a^2 + b^2$ và $y^2 = a^2 - b^2$ ($a > b$). Nói riêng, khi $b = a\sqrt{k}$ với $k = 1, 2, 3, \dots$ ta dựng được đoạn thẳng $x = a\sqrt{1 + k}$.

## II. Các bài toán ứng dụng

Dựa vào các kiến thức trên, chúng ta có thể giải quyết được rất nhiều bài toán dựng hình mà mấu chốt của nó là dựng các đoạn thẳng trong dạng biểu thức vô tỉ của các đoạn thẳng ban đầu.

Sau đây ta sử dụng các kiến thức trên để dựng một số đoạn thẳng vô tỉ có công thức phức tạp hơn.

**Bài toán 1.** *Cho trước đoạn thẳng $a$. Dựng đoạn thẳng $a\sqrt[4]{2}$.*

*Giải.* Dựng hình vuông $ABCD$ cạnh $a$ cho trước. Trên tia đối của tia $BD$, lấy $BE = a$. Dựng đường tròn đường kính $ED$. Qua $B$ dựng tia vuông góc với $ED$ cắt đường tròn tại $F$ thì $BF^2 = a \cdot a\sqrt{2} \implies BF = a\sqrt[4]{2}$ là đoạn phải dựng (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/dung-doan-vo-ti-h1.svg' | relative_url }}" alt="Hình 1 — Dựng đoạn thẳng a căn bậc bốn của 2">
  <figcaption>Hình 1</figcaption>
</figure>

**Bài toán 2.** *Cho trước một hình vuông cạnh $a$. Hãy cắt hình vuông trên ra không quá 10 phần để ghép lại thành 5 hình vuông nhỏ bằng nhau.*

*Giải.* Việc tạo ra 5 hình vuông cạnh $x$, từ hình vuông ban đầu cạnh $a$, tương đương với việc dựng đoạn thẳng $x = \frac{a\sqrt{5}}{5}$ nghĩa là:
$$5x^2 = a^2 \iff \left(\frac{5x}{2}\right)^2 = a^2 + \left(\frac{a}{2}\right)^2.$$

Từ đó: Dựng các trung điểm $M, N, P, Q$ của các cạnh tương ứng $AD, DC, CB, BA$ của hình vuông và cắt theo $BM, DP, AN, CQ$ ta sẽ được một hình vuông ở chính giữa (cạnh $x$), ngoài ra từ 4 mảnh tam giác và 4 mảnh hình thang đôi một ghép lại ta được 4 hình vuông nữa (cạnh $x$) (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/dung-doan-vo-ti-h2.svg' | relative_url }}" alt="Hình 2 — Cắt hình vuông cạnh a thành 5 hình vuông bằng nhau">
  <figcaption>Hình 2</figcaption>
</figure>

**Bài toán 3.** *Dựng tam giác vuông $ABC$ ($\widehat{A} = 90^\circ$) biết độ dài phân giác trong $AD = l$ và cạnh huyền $BC = a$.*

*Giải.* Ta đã biết:
$$2bc = l\sqrt{2}(b + c) \quad \text{và} \quad b^2 + c^2 = a^2$$
$$\implies (b + c)^2 - l\sqrt{2}(b + c) - a^2 = 0 \implies b + c = \frac{1}{2}\left(l\sqrt{2} + \sqrt{2l^2 + 4a^2}\right).$$

Do đó bài toán quy về dựng đoạn $b + c$ khi biết $l$ và $a$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/dung-doan-vo-ti-h3a.svg' | relative_url }}" alt="Hình 3a — Tam giác vuông ABC với phân giác AD = l">
  <figcaption>Hình 3a</figcaption>
</figure>

Trên Hình 3b: dựng hình vuông $MNPQ$ cạnh $l \implies MP = l\sqrt{2}$; dựng đoạn $PR = 2a$, vuông góc với $MP$ tại $P$. Từ đó $MR = \sqrt{2l^2 + 4a^2}$. Lấy trung điểm $K$ của $MR$ và đặt $KT = \frac{l\sqrt{2}}{2}$. Ta có $MT = \frac{1}{2}\left(l\sqrt{2} + \sqrt{2l^2 + 4a^2}\right)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/dung-doan-vo-ti-h3b.svg' | relative_url }}" alt="Hình 3b — Dựng đoạn MT bằng b + c">
  <figcaption>Hình 3b</figcaption>
</figure>

Trên Hình 3c: dựng tam giác vuông cân $BGH$ có $BG = BH = MT = \frac{1}{2}\left(l\sqrt{2} + \sqrt{2l^2 + 4a^2}\right)$, lấy $B$ làm tâm quay đường tròn bán kính $a$, cắt $GH$ tại $C$. Từ $C$ hạ $CA \perp BG$ tại $A$. Ta có tam giác vuông $ABC$ cần dựng thỏa mãn bài ra vì $BC = a$; $\widehat{A} = 90^\circ$; $b + c = \frac{1}{2}\left(l\sqrt{2} + \sqrt{2l^2 + 4a^2}\right)$
$$\implies 2(b + c) - l\sqrt{2} = \sqrt{2l^2 + 4a^2}$$
$$\implies (b + c)^2 - l\sqrt{2}(b + c) - a^2 = 0$$
$$\implies l = \frac{\sqrt{2}\,bc}{b + c} \implies l = AD$$
là đường phân giác trong của $\widehat{A} = 90^\circ$ ở tam giác vuông $ABC$. Bài toán luôn dựng được nếu $a \ge 2l$ (tồn tại $C$ trên $GH$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/275/figures/dung-doan-vo-ti-h3c.svg' | relative_url }}" alt="Hình 3c — Dựng tam giác vuông ABC từ tam giác vuông cân BGH">
  <figcaption>Hình 3c</figcaption>
</figure>

## III. Các bài tập tự luyện

1. Dựng ngũ giác đều cạnh $a$ cho trước.
2. Cắt một hình vuông cạnh $a$ cho trước thành 10 hình vuông bằng nhau.
3. Dựng thập giác đều cạnh $a$ cho trước.

> **Thông báo:** Bạn N.H. Việt ở Gia Lương (B.N) nhận được lá thư của bạn L.N. Hà ở Hoằng Hóa (T.H) mời tham gia chương trình chơi giải trí gửi phong bì kèm tiền 2.000đ theo dây chuyền và nói cuộc chơi do «Viện Toán học và Tuổi trẻ» tổ chức. Tạp chí Toán học và Tuổi trẻ lưu ý các bạn: **Tạp chí Toán học và Tuổi trẻ, Viện Toán học, Hội Toán học Việt Nam không tổ chức cuộc chơi trên.** — *THTT*
