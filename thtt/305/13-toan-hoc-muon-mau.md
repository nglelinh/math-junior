---
layout: thtt_article
title: "Toán học muôn màu: Quân mã đi theo ô trắng — Giải đáp «Cắt giấy một nhát thành hình sao»"
slug: "13-toan-hoc-muon-mau"
section: "Bìa 3"
author: "Phi Phi"
issue: 305
month: "11"
year: 2002
magazine_pages: "Bìa 3"
pages: "Bìa 3"
lang: vi
permalink: /thtt/305/13-toan-hoc-muon-mau/
---

## Quân mã đi theo ô trắng

Bàn cờ hình vuông gồm $n \times n$ ô vuông được tô hai màu đen (Đ) và trắng (T) sao cho hai ô bất kì chung cạnh thì khác màu và ô góc trên bên trái màu đen.

Quân "mã" đi từ ô trắng này đến ô trắng khác theo đường chéo của hình chữ nhật kích thước $2 \times 4$ ô (hoặc $4 \times 2$ ô). Trên Hình 1 chỉ ra một đường đi khép kín của quân mã lần lượt qua tất cả các ô trắng của bàn cờ $7 \times 7$ ô, mỗi ô trắng đi qua đúng $1$ lần.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-12-quan-ma-7x7.svg' | relative_url }}" alt="Hình 1 — Đường đi khép kín của quân mã qua tất cả các ô trắng trên bàn cờ 7x7">
  <figcaption>Hình 1</figcaption>
</figure>

### Dành cho bạn đọc

Hãy vẽ đường đi khép kín của quân mã liên tiếp qua tất cả các ô trắng (mỗi ô đúng $1$ lần) trong hai trường hợp:
1. Bàn cờ $6 \times 6$ ô. Nêu quy tắc chọn cách đi.
2. Bàn cờ $8 \times 8$ ô.

---

## Giải đáp: Cắt giấy một nhát thành hình sao

Cho mảnh giấy hình vuông $ABCD$.

### a) Cắt thành hình sao 6 cánh đều *(Hình 2)*

1. $BC \xrightarrow{EF} AD$;
2. $AD \xrightarrow{IJ} EF$, mở nếp gấp;
3. $FD \xrightarrow{GH} EA$;
4. $GE \to GM$ sao cho $M \in IJ$;
5. $GH \xrightarrow{GN} GM$ có $PG$, mở nếp gấp (4);
6. $GE \xrightarrow{GM} GN$.

Cắt theo đoạn $HP$ rồi mở ra, ta được hình sao $6$ cánh đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-13-cat-sao-6-canh.svg' | relative_url }}" alt="Hình 2 — Cách gấp và cắt một nhát thành hình sao 6 cánh đều">
  <figcaption>Hình 2</figcaption>
</figure>

### b) Cắt thành hình sao 5 cánh đều *(Hình 3)*

1. $AB \xrightarrow{HK} DC$;
2. $KH \to KP$ có $P \in AB$, mở nếp gấp (2) và (1);
3. $BC \xrightarrow{EF} AD$ có $G$;
4. $GE \xrightarrow{GP} GQ$;
5. $GM \xrightarrow{GN} GF$;
6. $G \xrightarrow{FS} I$, mở nếp gấp;
7. $GM \xrightarrow{GQ} GN$;
8. $GF \xrightarrow{GJ} GN$.

Cắt theo $FJ$ rồi mở ra được hình sao $5$ cánh gần đều.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/305/figures/fig-14-cat-sao-5-canh.svg' | relative_url }}" alt="Hình 3 — Cách gấp và cắt một nhát thành hình sao 5 cánh gần đều">
  <figcaption>Hình 3</figcaption>
</figure>

Kiểm tra sai số góc:
$$KP = KH = 2KB = 2a \implies PB = BK\sqrt{3} = a\sqrt{3} \implies PE = PB - EB = a(\sqrt{3} - 1),$$
$$\tan\alpha = \frac{PE}{GE} = \sqrt{3} - 1 \approx 0{,}7320 \implies \alpha \approx 36^\circ 12', \qquad 2\alpha \approx 72^\circ 24' \quad (\text{sai số } \Delta = 0^\circ 25').$$

*Tặng phẩm kì này thuộc về các bạn:* Đinh Thành Vinh (12 Lí, THPT chuyên Lê Quý Đôn, Quy Nhơn, Bình Định) và Trần Văn Viễn (12B, THPT Lê Quý Đôn, Thạch Hà, Hà Tĩnh).
