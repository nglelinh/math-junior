---
layout: thtt_article
title: "Hình sao Poinsot"
slug: "02-hinh-sao-poinsot"
section: "Dành cho Trung học cơ sở"
author: "Hoàng Chúng"
issue: 267
month: "09"
year: 1999
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/267/02-hinh-sao-poinsot/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Bạn hãy xem hình 1. Để có hình 1, ta phải kẻ bao nhiêu đoạn thẳng? Bạn có thể trả lời câu hỏi đó sau khi giải bài tập số 5, trang 40, sách giáo khoa Hình học 8: *Tính số đường chéo của ngũ giác, lục giác, $n$-giác.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/poinsot-h1.svg' | relative_url }}" alt="Hình 1 — Hình sao Poinsot hợp P(24, >= 1)">
  <figcaption>Hình 1</figcaption>
</figure>

Hình 1 cũng như các hình 2 và 3 là các ví dụ về *hình sao Poinsot* (Poangxô) do nhà toán học Pháp Louis Poinsot (1777–1859) xây dựng.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/poinsot-h2.svg' | relative_url }}" alt="Hình 2 — Hình sao Poinsot hợp P(23, >= 10)">
  <figcaption>Hình 2</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/poinsot-h3.svg' | relative_url }}" alt="Hình 3 — Hình sao Poinsot hợp P(37, >= 17)">
  <figcaption>Hình 3</figcaption>
</figure>

Trên đường tròn, lấy $n$ điểm là đầu mút của $n$ cung bằng nhau (mỗi cung bằng $\alpha = \dfrac{360^\circ}{n}$) và đánh số các điểm từ $1$ đến $n$ theo chiều kim đồng hồ (hình 4). Hai đầu mút của một cung $d\alpha$ với $d$ là số tự nhiên nhỏ hơn $n$ được gọi là *cặp điểm cách nhau $d$*. Ví dụ: Các cặp điểm $1$ và $2$, $n$ và $1$ đều cách nhau $1$, cặp điểm $3$ và $5$ cách nhau $2$, cặp điểm $4$ và $n$ cách nhau $4$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/poinsot-h4.svg' | relative_url }}" alt="Hình 4 — Đường tròn chia n cung bằng nhau">
  <figcaption>Hình 4</figcaption>
</figure>

Chú ý rằng cặp điểm cách nhau $d$ cũng cách nhau $n - d$ (vì có 2 cách tính: theo chiều quay của kim đồng hồ và ngược lại). Ví dụ nếu có $10$ điểm thì cặp điểm cách nhau $4$ cũng là cặp điểm cách nhau $6$. Do đó chỉ cần xét với mọi $d$ thỏa mãn $1 \le d \le \left[\dfrac{n}{2}\right]$ hoặc $\left[\dfrac{n+1}{2}\right] \le d \le n - 1$.

*Trên đường tròn có $n$ điểm cách đều, nếu nối mọi cặp điểm cách nhau $d$ ta được một hình gọi là **hình sao Poinsot đơn cấp $n$**, kí hiệu $P(n, d)$.*

**Ví dụ:**

Với $n = 5$, ta có hai hình sao Poinsot đơn cấp $5$: $P(5, 1)$ là hình ngũ giác đều (hình 5a) và $P(5, 2)$ là hình sao năm cánh (hình 5b).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/poinsot-h5.svg' | relative_url }}" alt="Hình 5 — Các hình sao Poinsot đơn cấp 5">
  <figcaption>Hình 5</figcaption>
</figure>

Với $n = 8$, ta có 4 hình sao Poinsot đơn cấp $8$: hình $P(8, 1)$ là hình bát giác đều (hình 6a); hình $P(8, 2)$ có được bằng cách nối mọi cặp điểm cách nhau $2$ (hình 6b), hình $P(8, 3)$ là hình sao 8 cánh (hình 6c) và hình $P(8, 4)$ có được bằng cách nối mọi cặp điểm cách nhau $4$ (hình 6d).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/267/figures/poinsot-h6.svg' | relative_url }}" alt="Hình 6 — Các hình sao Poinsot đơn cấp 8">
  <figcaption>Hình 6</figcaption>
</figure>

Dễ thấy rằng *số hình sao Poinsot đơn cấp $n$ bằng $n - \left[\dfrac{n+1}{2}\right]$, nghĩa là bằng $\dfrac{n}{2}$ nếu $n$ chẵn và bằng $\dfrac{n-1}{2}$ nếu $n$ lẻ.*

**Ví dụ:** Có $2$ hình sao Poinsot đơn cấp $4$; $3$ hình cấp $6$; $2$ hình cấp $5$; $3$ hình cấp $7$, ... (bạn hãy vẽ hình và kiểm tra lại).

*Trên đường tròn có $n$ điểm cách đều nhau nếu nối mọi cặp điểm cách nhau ít nhất là $d$ với $1 \le d \le \left[\dfrac{n}{2}\right]$ thì ta được **hình sao Poinsot hợp**, kí hiệu $P(n, \ge d)$.*

Hình 1 là hình sao Poinsot hợp $P(24, \ge 1)$, có được bằng cách nối mọi cặp điểm trên đường tròn có $24$ điểm. Hình 2 là hình $P(23, \ge 10)$, có được bằng cách nối mọi cặp điểm cách nhau ít nhất là $10$ (tức là cách nhau $10$ và $11$) trên đường tròn có $23$ điểm; tương tự, hình 3 là hình $P(37, \ge 17)$.

Trở lại các hình sao Poinsot đơn. Ta có thể vẽ các hình $P(8, 1)$ và $P(8, 3)$ (hình 6a và 6c) liền một nét, không phải nhấc bút lên, các hình như thế được gọi là các *hình sao Poinsot đều*, còn các hình $P(8, 2)$ và $P(8, 4)$ (hình 6b và 6d) không thể vẽ liền một nét gọi là các *hình sao Poinsot không đều*.

Một câu hỏi được đặt ra là: *với $n$ điểm cách đều nhau trên đường tròn đã cho, có tất cả bao nhiêu hình sao Poinsot đều?* Poinsot đã chứng minh rằng: *hình sao $P(n, d)$ là đều khi và chỉ khi $n$ và $d$ nguyên tố cùng nhau, tức là $\text{ƯCLN}(n, d) = 1$ (bạn thử chứng minh lại điều này!).*

Từ đó, suy ra rằng số $S(n)$ các hình sao Poinsot đều cấp $n$ bằng số các số dương nhỏ hơn $\dfrac{n}{2}$ và nguyên tố với $n$.

**Ví dụ:** Với $n = 4$ thì chỉ có số $1$ ($< \dfrac{4}{2}$) là nguyên tố với $4$, vì vậy chỉ có một hình sao Poinsot đều cấp $4$; với $n = 5$ thì có hai số $1$ và $2$ ($< \dfrac{5}{2}$) là nguyên tố với $5$, vì vậy cả hai hình sao Poinsot cấp $5$ là đều; với $n = 6$ thì chỉ có số $1$ ($< \dfrac{6}{2}$) là nguyên tố với $6$, vì vậy trong ba hình sao Poinsot cấp $6$ chỉ có một hình sao đều.

Số $S(n)$ có thể tính bằng công thức sau đây.

Gọi $p, q, \dots, x$ là mọi thừa số nguyên tố phân biệt của $n$, ta có:
$$S(n) = \frac{n}{2}\left(1 - \frac{1}{p}\right)\left(1 - \frac{1}{q}\right)\dots\left(1 - \frac{1}{x}\right).$$

Nếu $n$ là số nguyên tố thì:
$$S(n) = \frac{n}{2}\left(1 - \frac{1}{n}\right) = \frac{n-1}{2}.$$

**Ví dụ:**

- Vì $4 = 2^2$, nên $S(4) = \dfrac{4}{2}\left(1 - \dfrac{1}{2}\right) = 1$,
- Vì $6 = 2 \cdot 3$, nên $S(6) = \dfrac{6}{2}\left(1 - \dfrac{1}{2}\right)\left(1 - \dfrac{1}{3}\right) = 1$,
- Vì $9 = 3^2$, nên $S(9) = \dfrac{9}{2}\left(1 - \dfrac{1}{3}\right) = 3$,
- Vì $11$ là số nguyên tố nên $S(11) = \dfrac{11-1}{2} = 5$.

Chú ý rằng nếu gọi $\varphi(n)$ là số các số dương nhỏ hơn $n$ và nguyên tố với $n$ thì $\varphi(n) = 2 \cdot S(n)$. Số $\varphi(n)$ có mặt trong định lí Euler (Ơle) sau đây (mở rộng của định lí Fermat (Phecma)):

*Nếu $n$ là số nguyên dương bất kì và $\varphi(n)$ là số các số dương nhỏ hơn $n$ và nguyên tố với $n$ thì $a^{\varphi(n)} - 1$ chia hết cho $n$, với mọi số nguyên $a$ nguyên tố với $n$.*

Hình học và số học có khi gần gũi với nhau như vậy đó!

Các hình sao Poinsot không chỉ có ý nghĩa về nghệ thuật trang trí như tác giả của chúng đã nghĩ ra mà ngày nay còn giúp giải nhiều bài toán phức tạp trên máy tính.
