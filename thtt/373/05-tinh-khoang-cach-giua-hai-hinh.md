---
layout: thtt_article
title: "Tính khoảng cách giữa hai hình"
slug: "05-tinh-khoang-cach-giua-hai-hinh"
section: "Bạn đọc tìm tòi"
author: "Bùi Tuấn Ngọc – Đặng Xuân Sơn (GV THPT NK Trần Phú, Hải Phòng)"
issue: 373
month: "07"
year: 2008
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/373/05-tinh-khoang-cach-giua-hai-hinh/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/photos/banner-ban-doc-tim-toi.webp' | relative_url }}" alt="Chuyên mục Bạn đọc tìm tòi">
</figure>

*Trong hình học giải tích chúng ta đã xây dựng được công thức tính khoảng cách từ một điểm đến một đường thẳng hoặc một mặt phẳng... Trong bài viết này chúng tôi đưa ra định nghĩa về khoảng cách tổng quát hơn – đó là khoảng cách giữa hai tập hợp điểm (gọi là hình), đồng thời nêu ra một cách tính khoảng cách giữa chúng.*

## I. Khoảng cách từ một điểm đến một hình

Trên mặt phẳng ta nói độ dài $AT$ là khoảng cách từ điểm $A$ đến hình $(H)$ (hình $(H)$ được xét ở bài báo này là các hình hình học dạng quen thuộc như elip, parabol, hyperbol) nếu $T \in (H)$ và $AT \le AM$ với mọi $M \in (H)$. Kí hiệu là $d_A(H) = AT$.

**Nhận xét 1.**
- Nếu điểm $A$ thuộc hình $(H)$ thì $d_A(H) = 0$.
- Nếu có đường thẳng $\Delta$ thoả mãn hai tính chất:
  i) $A$ và $(H)$ nằm khác phía so với $\Delta$;
  ii) $\Delta$ tiếp xúc với $(H)$ tại điểm $T$ mà $AT \perp \Delta$
  thì $d_A(H) = AT$.

### Thí dụ 1

*Cho hình $(H) = \left\{(x ; y) \mid \dfrac{x^2}{4} + y^2 \le 1\right\}$ và điểm $A(0 ; -2)$. Hãy tính khoảng cách từ điểm $A$ đến hình $(H)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-05-hinh-1.svg' | relative_url }}" alt="Hình 1 — Khoảng cách từ điểm A đến miền elip (H)">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải.** (h. 1). Dễ thấy, $A$ không thuộc $(H)$, biên của $(H)$ là elip $(E)$ có PT: $\dfrac{x^2}{4} + y^2 = 1$. $(E)$ nhận đường $y = -1$ làm tiếp tuyến $\Delta$, tại tiếp điểm $T(0 ; -1)$, $A$ và $(H)$ nằm khác phía so với $\Delta$ và $\Delta \perp AT$. Vậy $d_A(H) = AT = 1$. $\square$

### Thí dụ 2

*Cho hình $(H) = \{(x ; y) \mid y \ge x^2\}$ và điểm $A(3 ; 0)$. Tính khoảng cách từ điểm $A$ đến hình $(H)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-05-hinh-2.svg' | relative_url }}" alt="Hình 2 — Khoảng cách từ điểm A(3;0) đến miền parabol y >= x^2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** (h. 2). Dễ thấy, $A$ không thuộc hình $(H)$, biên của $(H)$ là parabol $(P)$ có PT: $y = x^2$.

Tiếp tuyến $\Delta$ với $(P)$ tại $T(a ; a^2)$ có hệ số góc là $2a$. Vectơ pháp tuyến của $(P)$ tại $T$ là $\vec{n} = (2a ; -1)$, $\vec{n}$ cùng phương với $\overrightarrow{AT} = (a - 3 ; a^2)$ nếu:

$$\frac{2a}{a - 3} = \frac{-1}{a^2} \Leftrightarrow 2a^3 + a - 3 = 0 \Leftrightarrow a = 1 \quad \text{nên } T(1 ; 1).$$

Do đó, $d_A(H) = AT = \sqrt{5}$. $\square$

## II. Khoảng cách giữa hai hình

Cho hai hình $(H)$ và $(H')$, ta nói độ dài $AT$ ($A \in (H), T \in (H')$) là khoảng cách giữa hai hình $(H)$ và $(H')$ nếu $AT \le MN$, với mọi $M \in (H), N \in (H')$. Kí hiệu là $d\bigl((H), (H')\bigr) = AT$.

**Nhận xét 2.** Để tìm khoảng cách giữa hai hình $(H)$ và $(H')$ (trong đó $(H)$ hoặc $(H')$ là các đường cong bậc hai quen thuộc), ta tìm tiếp tuyến với hình này sao cho nó gần hình kia nhất. Tiếp tuyến ấy phân chia mặt phẳng thành hai phần mà mỗi hình đang xét nằm về hai phần khác nhau của tiếp tuyến đó.

### Thí dụ 3

*Cho $(P): y = x^2$ và đường thẳng $(l): y = 4x - 1$ (lưu ý: theo lời giải khoảng cách là $\dfrac{3}{\sqrt{17}}$, đường thẳng tương ứng không cắt $(P)$ là $y = 4x - 7$). Tính khoảng cách từ $(l)$ tới $(P)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-05-hinh-3.svg' | relative_url }}" alt="Hình 3 — Khoảng cách giữa đường thẳng (l) và parabol (P)">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** (h. 3). Dễ thấy, $(l)$ không cắt $(P)$. Gọi $\Delta$ là đường thẳng song song với $(l)$ và tiếp xúc với $(P)$. Khi đó hệ số góc của $\Delta$ là $k = 4$ và tiếp điểm $T$ có hoành độ thoả mãn: $2x = 4$, suy ra $T(2 ; 4)$. Khoảng cách cần tìm là $d\bigl((l), (P)\bigr) = d_T(l) = \dfrac{3}{\sqrt{17}}$. $\square$

### Thí dụ 4

*Cho đường elip $(E)$ có phương trình $\dfrac{x^2}{4} + \dfrac{y^2}{9} = 1$ và hai đường thẳng $(a): 2x + y - 1 = 0$ và $(b): 2x + y + 6 = 0$. Tính khoảng cách giữa đường thẳng $(a)$ và $(E)$; giữa đường thẳng $(b)$ và $(E)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-05-hinh-4.svg' | relative_url }}" alt="Hình 4 — Elip (E) và các đường thẳng song song">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** (h. 4). Tiếp tuyến với $(E)$ và song song với $(a)$ là đường thẳng $\Delta$ có dạng: $2x + y + c = 0$.

Điều kiện cần và đủ để $\Delta$ tiếp xúc với $(E)$ là $4 \cdot 4 + 9 = c^2 \Leftrightarrow c = \pm 5$, ta được hai đường thẳng: $\Delta: 2x + y - 5 = 0$ và $\Delta': 2x + y + 5 = 0$, cùng tiếp xúc với $(E)$. Dễ thấy, $(a)$ nằm giữa $\Delta$ và $\Delta'$ nên $d\bigl((a), (E)\bigr) = 0$, còn $\Delta'$ nằm giữa $b$ và $\Delta$ nên

$$d\bigl((b), (E)\bigr) = d_b(\Delta') = \frac{1}{\sqrt{5}}.$$

### Thí dụ 5

*Tìm khoảng cách từ đường cong $(C)$ có phương trình $y = x^4 + x^2$ tới đường $(l)$ có phương trình $y = 6x - 5$.*

**Lời giải.** Tiếp tuyến với $(C)$ song song với $(l)$ là đường thẳng $\Delta$ có hệ số góc $k = 6$, do đó tiếp điểm có hoành độ là nghiệm của PT:

$$4x^3 + 2x - 6 = 0 \Leftrightarrow 2(x - 1)(2x^2 + 2x + 3) = 0 \Leftrightarrow x = 1.$$

Do đó $\Delta$ có PT dạng: $y = 6(x - 1) + 2 = 6x - 4$.

Ta chứng minh được $x^4 + x^2 \ge 6x - 4 > 6x - 5$ với mọi $x$, do đó $\Delta$ chia mặt phẳng thành hai phần mà $(C)$ và $(l)$ nằm về hai nửa mặt phẳng bờ là $\Delta$. Như vậy, $d\bigl((l), (C)\bigr) = d\bigl((l), (\Delta)\bigr) = \dfrac{1}{\sqrt{37}}$. $\square$

### Thí dụ 6

*Tìm khoảng cách giữa hai parabol $(P): y = x^2$ và $(C): y = -x^2 + 12x - 36$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/373/figures/fig-05-hinh-5.svg' | relative_url }}" alt="Hình 5 — Khoảng cách giữa hai parabol (P) và (C)">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** (h. 5). Ta thấy $(P)$ và $(C)$ không cắt nhau, tiếp tuyến với $(P)$ tại $M(a ; a^2)$ là $\Delta$ có vectơ pháp tuyến là $\vec{n}_1 = (2a ; -1)$, tiếp tuyến với $(C)$ tại $N(b ; -b^2 + 12b - 36)$ là $\Delta'$ có vectơ pháp tuyến là $\vec{n}_2 = (-2b + 12 ; -1)$. Đoạn $MN$ là ngắn nhất nếu $\Delta \parallel \Delta'$ và vuông góc với $MN$.

- $\Delta$ và $\Delta'$ song song với nhau khi và chỉ khi $2a = -2b + 12$.
- $\overrightarrow{MN}$ và $\vec{n}_2$ cùng phương khi và chỉ khi

$$\frac{2b - 6}{-2b + 12} = \frac{-2(b - 6)^2}{-1} \tag{*}$$

Với $\overrightarrow{MN} = (b - a ; -(b - 6)^2 - a^2)$, giải PT $(*)$ được nghiệm $b = 5$, suy ra $MN = 5\sqrt{2}$. $\square$

### Thí dụ 7

*Tìm hai điểm trên mỗi nhánh đồ thị $(C)$ có phương trình $y = x + \dfrac{1}{x}$ sao cho khoảng cách giữa hai điểm đó là nhỏ nhất.*

**Lời giải.** Lấy $M\left(a ; a + \dfrac{1}{a}\right)$; $N\left(b ; b + \dfrac{1}{b}\right)$ với $ab < 0$ thì chúng không cùng thuộc một nhánh của $(C)$. Tiếp tuyến với $(C)$ tại $M, N$ tương ứng là $\Delta, \Delta'$ lần lượt có vectơ pháp tuyến là $\vec{n}_1 = \left(1 - \dfrac{1}{a^2} ; -1\right)$; $\vec{n}_2 = \left(1 - \dfrac{1}{b^2} ; -1\right)$. Đoạn $MN$ ngắn nhất nếu $\Delta, \Delta'$ song song với nhau và $\overrightarrow{MN}, \vec{n}_1$ cùng phương.

- $\Delta, \Delta'$ song song khi $1 - \dfrac{1}{a^2} = 1 - \dfrac{1}{b^2} \Rightarrow a = -b$ (vì $ab < 0$), $N\left(-a ; -a - \dfrac{1}{a}\right)$, $\overrightarrow{NM} = \left(2a ; 2a + \dfrac{2}{a}\right)$.
- $\overrightarrow{MN}$ và $\vec{n}_1$ cùng phương khi và chỉ khi

$$\frac{2a}{1 - \dfrac{1}{a^2}} = \frac{2\left(a + \dfrac{1}{a}\right)}{-1} \Leftrightarrow a = \pm \frac{1}{\sqrt[4]{2}}.$$

Vậy $M, N$ cần tìm có hoành độ là $\pm\dfrac{1}{\sqrt[4]{2}}$. $\square$

Nhân đây chúng tôi xin đưa ra một số bài tập cùng câu hỏi mở để bạn đọc tham khảo thêm.

## Bài tập

1. Tìm khoảng cách từ hyperbol $(H): \dfrac{x^2}{4} - \dfrac{y^2}{9} = 1$ tới đường thẳng $(d)$ có phương trình $y = 2x - 1$.
2. Tìm khoảng cách giữa hai nhánh của đồ thị có PT: $y = \dfrac{x^2}{x - 2}$.
3. Đưa thí dụ tính khoảng cách từ một điểm nằm trong elip $(E)$ tới $(E)$.
4. Đưa thí dụ tính khoảng cách từ một điểm nằm trong parabol $(P)$ tới $(P)$.
5. Đưa thí dụ tính khoảng cách từ một điểm đến đồ thị hàm đa thức bậc ba.
