---
layout: thtt_article
title: "Về một dạng toán hình học tổ hợp"
slug: "03-ve-mot-dang-toan-hinh-hoc-to-hop"
section: "Dành cho Trung học cơ sở"
author: "Vũ Hữu Bình (GV THCS Trưng Vương – Hà Nội)"
issue: 265
month: "07"
year: 1999
magazine_pages: "4–5"
pages: "4–5"
lang: vi
permalink: /thtt/265/03-ve-mot-dang-toan-hinh-hoc-to-hop/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Tiếp nối bài viết trên THTT số 11/1998 về dạng toán chứng minh tồn tại hai điểm có khoảng cách không vượt quá $a$ (tức tồn tại hình tròn bán kính $1$ chứa ít nhất $2$ trong $1000$ điểm cho trước trong hình tròn bán kính $30$), ta đặt câu hỏi ngược lại: có tồn tại một hình tròn bán kính $r \le 1$ nằm trong hình đã cho mà *không chứa điểm nào* trong các điểm đã cho hay không?

## Bài toán 1

Cho $1000$ điểm nằm bên trong hình tròn bán kính $33$. Chứng minh rằng tồn tại một hình tròn bán kính $1$ nằm trọn trong hình tròn ban đầu mà không chứa điểm nào trong $1000$ điểm đã cho.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-03-1.svg' | relative_url }}" alt="Hình 1 — Thu nhỏ hình tròn bán kính 33 xuống 32 và mở rộng 1000 điểm">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** Dựng $1000$ hình tròn bán kính $1$ có tâm lần lượt tại $1000$ điểm đã cho. Gọi $I$ là tâm hình tròn bán kính $33$ ban đầu và xét hình tròn đồng tâm $(I; 32)$ với $32 = 33 - 1$ (Hình 1).

Gọi $S_1$ là diện tích phần hợp của $1000$ hình tròn bán kính $1$ (có thể giao nhau), còn $S_2$ là diện tích hình tròn $(I; 32)$. Ta có:
$$S_1 \le 1000 \cdot \pi \cdot 1^2 = 1000\pi, \qquad S_2 = \pi \cdot 32^2 = 1024\pi.$$
Vì $S_1 < S_2$, tồn tại điểm $Q$ thuộc hình tròn $(I; 32)$ nhưng nằm ngoài cả $1000$ hình tròn bán kính $1$. Khi đó hình tròn $(Q; 1)$ nằm trọn trong $(I; 33)$ và không chứa điểm nào trong $1000$ điểm đã cho.

## Bài toán 2

Bên trong hình vuông cạnh $100$ có $30$ đồng xu hình tròn bán kính $1$. Chứng minh rằng:

a) Tồn tại tấm bìa hình tròn bán kính $7{,}5$ nằm trong hình vuông mà không chồm lên đồng xu nào.

b) Tồn tại tấm bìa hình vuông cạnh $10$ nằm trong hình vuông ban đầu mà không chồm lên đồng xu nào.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-03-2.svg' | relative_url }}" alt="Hình 2 — Thu nhỏ hình vuông cạnh 100 thành 85">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.**

a) Dựng $30$ hình tròn bán kính $1 + 7{,}5 = 8{,}5$ đồng tâm với $30$ đồng xu, và dựng hình vuông đồng tâm với hình vuông ban đầu có cạnh $100 - 2 \cdot 7{,}5 = 85$ (Hình 2).

Gọi $S_1$ là diện tích hợp của $30$ hình tròn bán kính $8{,}5$ và $S_2 = 85^2$ là diện tích hình vuông cạnh $85$. Ta có:
$$S_1 \le 30 \cdot \pi \cdot 8{,}5^2 < 100 \cdot 8{,}5^2 = 85^2 = S_2.$$
Do đó tồn tại điểm $Q$ nằm trong hình vuông cạnh $85$ và ở ngoài mọi hình tròn bán kính $8{,}5$. Hình tròn $(Q; 7{,}5)$ nằm gọn trong hình vuông cạnh $100$ và không giao đồng xu nào.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-03-3.svg' | relative_url }}" alt="Hình 3 — Hình vuông nội tiếp hình tròn (Q; 7,5)">
  <figcaption>Hình 3</figcaption>
</figure>

b) Xét hình vuông $ABCD$ nội tiếp hình tròn $(Q; 7{,}5)$ ở câu a (Hình 3). Cạnh của nó là $AB = 7{,}5\sqrt{2} > 10$, nên bên trong $ABCD$ luôn đặt được một hình vuông cạnh $10$ thỏa mãn bài toán.

**Nhận xét.** Hai bài toán trên cùng theo một ý tưởng: "mở rộng" các đối tượng bên trong (điểm thành hình tròn bán kính $1$, hình tròn bán kính $1$ thành bán kính $8{,}5$) đồng thời "thu nhỏ" hình bao bên ngoài (hình tròn bán kính $33 \to 32$, hình vuông cạnh $100 \to 85$).

## Bài toán 3

Trong hình chữ nhật kích thước $13 \times 14$ đặt $8$ tấm bìa hình vuông cạnh $2$. Chứng minh tồn tại hình tròn bán kính $1$ nằm trong hình chữ nhật mà không chồm lên tấm bìa nào.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-03-4.svg' | relative_url }}" alt="Hình 4 — Mở rộng hình vuông cạnh 2 thành cạnh 4 trong hình chữ nhật 13x14">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** Mở rộng mỗi hình vuông cạnh $2$ thành hình vuông đồng tâm cạnh $4$ và thu nhỏ hình chữ nhật $13 \times 14$ thành hình chữ nhật đồng tâm $11 \times 12$ (Hình 4).

Gọi $S_1$ là diện tích hợp của $8$ hình vuông cạnh $4$, $S_2$ là diện tích hình chữ nhật $11 \times 12$. Ta có:
$$S_1 \le 8 \cdot 4^2 = 128 < 132 = 11 \cdot 12 = S_2.$$
Suy ra có điểm $Q$ trong hình chữ nhật $11 \times 12$ nằm ngoài cả $8$ hình vuông cạnh $4$. Hình tròn $(Q; 1)$ nằm trong hình chữ nhật $13 \times 14$ và rời với cả $8$ tấm bìa.

## Bài toán 4

Trong hình chữ nhật kích thước $12{,}5 \times 14$ đặt $8$ tấm bìa hình vuông cạnh $2$. Chứng minh tồn tại hình tròn bán kính $1$ nằm trong hình chữ nhật mà không chồm lên tấm bìa nào.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/265/figures/fig-03-5.svg' | relative_url }}" alt="Hình 5 — Hình lân cận bán kính 1 của hình vuông cạnh 2">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Thay vì mở rộng hình vuông cạnh $2$ thành hình vuông cạnh $4$ (hơi dư diện tích ở $4$ góc), ta chỉ mở rộng thành *hình lân cận bán kính $1$* gồm hình vuông trung tâm cạnh $2$, bốn hình chữ nhật kích thước $1 \times 2$ và bốn góc phần tư hình tròn bán kính $1$ (Hình 5).

Diện tích mỗi hình lân cận là:
$$2^2 + 4 \cdot 1 \cdot 2 + \pi \cdot 1^2 = 12 + \pi < 15{,}2.$$
Tổng diện tích $S_1$ của $8$ hình lân cận thỏa mãn $S_1 \le 8 \cdot 15{,}2 = 121{,}6$. Trong khi đó, hình chữ nhật thu nhỏ đồng tâm kích thước $10{,}5 \times 12$ có diện tích $S_2 = 10{,}5 \cdot 12 = 126 > S_1$. Vậy tồn tại điểm $Q$ trong hình chữ nhật $10{,}5 \times 12$ nằm ngoài cả $8$ hình lân cận, và hình tròn $(Q; 1)$ thỏa mãn đề bài.

## Bài toán 5

Trong hình vuông cạnh $100$ có $63$ đồng xu hình tròn bán kính $1$. Chứng minh tồn tại tấm bìa hình vuông cạnh $10$ nằm trong hình vuông ban đầu mà không chồm lên đồng xu nào.

**Lời giải.** Xét $63$ tâm của $63$ đồng xu nằm trong hình vuông cạnh $100$. Chia hình vuông lớn thành $64$ ô vuông bằng nhau, mỗi ô có cạnh $100 : 8 = 12{,}5$. Theo nguyên lí Đirichlê, tồn tại ít nhất một ô vuông $ABCD$ không chứa điểm nào trong $63$ tâm đồng xu. Thu nhỏ ô $ABCD$ đồng tâm lại thành hình vuông $EFGH$ cạnh $10$ (cách mỗi cạnh của $ABCD$ một khoảng $1{,}25 > 1$), khi đó hình vuông $EFGH$ hoàn toàn không chồm lên bất kì đồng xu nào.

## Tổng kết phương pháp

Cả năm bài toán trên cùng thuộc mô hình hình học tổ hợp: cho trước một số hình $B$ nằm trong hình $A$, chứng minh tồn tại hình $C$ nằm trong $A$ và không giao với hình $B$ nào.

- Với các bài 1–4: thu nhỏ hình $A$ và mở rộng các hình $B$ (bằng hình lân cận) rồi so sánh tổng diện tích.
- Với bài 5: phân chia hình $A$ thành nhiều phần rời nhau, dùng nguyên lí Đirichlê để chọn phần trống rồi thu nhỏ để chứa hình $C$.

## Bài tập luyện tập

1. Trong tờ giấy hình tròn bán kính $10$ có $80$ điểm. Có thể cắt ra từ tờ giấy đó một hình tròn bán kính $1$ không chứa điểm nào trong $80$ điểm đã cho hay không?
2. Trong hình vuông cạnh $14$ đặt $17$ hình vuông nhỏ cạnh $1$. Chứng minh rằng trong hình vuông lớn đặt được một hình tròn bán kính $1$ không chứa điểm nào của các hình vuông nhỏ.
3. Trong hình chữ nhật $40 \times 50$ có $120$ tấm bìa hình vuông cạnh $2$. Chứng minh trong hình chữ nhật vẫn còn chỗ trống để đặt một tấm bìa hình tròn bán kính $1$.
4. Trong hình chữ nhật $13\,\text{cm} \times 14\,\text{cm}$ có $10$ tấm bìa ngũ giác lồi, mỗi tấm có diện tích không quá $3\,\text{cm}^2$ và chu vi không quá $6\,\text{cm}$. Chứng minh tồn tại hình tròn bán kính $1\,\text{cm}$ nằm trong hình chữ nhật mà không cắt tấm bìa nào.
5. Trong hình chữ nhật $10 \times 100$ có $95$ hình tròn nhỏ bán kính $1$. Chứng minh tồn tại hình vuông cạnh $5$ nằm trong hình chữ nhật mà không chứa điểm nào của các hình tròn nhỏ.
6. Trong một rừng thông hình vuông cạnh $1000\,\text{m}$ có $4500$ cây thông, mỗi cây có đường kính $0{,}5\,\text{m}$. Chứng minh tồn tại mảnh đất hình chữ nhật kích thước $10\,\text{m} \times 20\,\text{m}$ trong khu rừng không chứa cây thông nào.
