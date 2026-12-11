---
layout: thtt_article
title: "Đường hình tim"
slug: "01-duong-hinh-tim"
section: "Bìa 2 & tr. 27"
author: "TS. Trần Đình Viện"
issue: 327
month: "09"
year: 2004
magazine_pages: "Bìa 2 & tr. 27"
pages: "Bìa 2 & tr. 27"
lang: vi
permalink: /thtt/327/01-duong-hinh-tim/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/photos/portrait-tran-dinh-vien.webp' | relative_url }}" alt="Chân dung TS. Trần Đình Viện">
  <figcaption>TS. Trần Đình Viện</figcaption>
</figure>

> **TS. TRẦN ĐÌNH VIỆN** sinh ngày 13.05.1936 tại xã Xuân Lâm, huyện Nam Đàn, tỉnh Nghệ An, tốt nghiệp ĐHSP Hà Nội 8.1957, về dạy toán tại trường cấp 3 Huỳnh Thúc Kháng, Nghệ An và sau đó tại trường Sư phạm Trung cấp Nghệ An. Từ 1962 đến 1998 là cán bộ giảng dạy khoa Toán trường ĐHSP Vinh, có thời gian làm Phó Chủ nhiệm khoa Toán. Năm 1970 ông bảo vệ luận án Tiến sĩ chuyên ngành Hình học tại Ba Lan. Từ 1990–1994 làm chuyên gia giáo dục tại ĐHBK Laghouat (Algêria). Đến với bạn yêu toán trẻ tuổi khi mình đã xấp xỉ tuổi "cổ lai hy" ông cảm thấy như được trẻ lại. Ông có nhiều bài viết trên THTT về các đường cong và mặt cong.

### 1. Định nghĩa

Trong mặt phẳng với hệ tọa độ Đềcác vuông góc $Oxy$, $\mathscr{C}$ là đường tròn đường kính $OA = 2r$. Với mỗi điểm $B$ thuộc $\mathscr{C}$, lấy điểm $M$ trên đường thẳng $OB$ sao cho $OM = 2r - 2r\cos t$ với $t$ là số đo góc (tính theo rad) của góc $(Ox; OB)$. Khi cho điểm $B$ chạy trên $\mathscr{C}$, điểm $M$ chuyển động vạch nên một đường cong có dạng hình tim, được gọi là *đường hình tim* hay đường *Các-đi-ô-it (Cardioid)*.

*Chú ý.* Định nghĩa khác về đường hình tim như sau: Quỹ đạo của điểm $M$ gắn trên đường tròn $\mathscr{C}'$ bán kính $r$ khi $\mathscr{C}'$ lăn không trượt ở phía ngoài đường tròn cố định $\mathscr{C}$ có cùng bán kính $r$, gọi là đường Các-đi-ô-it. Đó là trường hợp đặc biệt của đường Ê-pi-xy-clô-it khi hai đường tròn $\mathscr{C}$ và $\mathscr{C}'$ có cùng bán kính $r$. (Xem THTT số 316 – tháng 10/2003 bài "Đường cong Ê-pi-xy-clô-it").

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/b2-hinh-1a.svg' | relative_url }}" alt="Hình 1a — Dựng điểm M trên đường hình tim khi t thuộc (pi/2; 3pi/2)">
  <figcaption>Hình 1a</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/b2-hinh-1b.svg' | relative_url }}" alt="Hình 1b — Dựng điểm M trên đường hình tim khi t thuộc (-pi/2; pi/2)">
  <figcaption>Hình 1b</figcaption>
</figure>

### 2. Phương trình của đường hình tim

Giả sử $(x; y)$ là tọa độ của điểm động $M$ đối với hệ tọa độ $Oxy$. Theo định nghĩa có:

$$\begin{cases} x = OM\cos t \\ y = OM\sin t \end{cases}$$

mà $OM = 2r(1 - \cos t)$ nên phương trình của đường hình tim theo tham số $t$ là:

$$\begin{cases} x = 2r(1 - \cos t)\cos t \\ y = 2r(1 - \cos t)\sin t \end{cases} \quad (1)$$

- Khi $B$ trùng với gốc $O$ thì $M$ trùng với gốc $O$.
- Với $t = \dfrac{\pi}{2}$ và $t = -\dfrac{\pi}{2}$ thì $\cos t = 0$ nên $OM = 2r$, ta có $M_1(0, 2r)$ và $M_2(0, -2r)$.
- Với $t \in \left(\dfrac{\pi}{2}; \dfrac{3\pi}{2}\right)$ thì $\cos t < 0$ nên $OM = 2r + OA\cos\widehat{BOA} = 2r + OB$ (h. 1a).
- Với $t \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$ thì $\cos t > 0$ nên $OM = 2r - OA\cos\widehat{BOA} = 2r - OB$ (h. 1b).

Từ (1) tính được *phương trình của đường hình tim* theo hệ tọa độ Đề-các vuông góc nói trên là:

$$(x^2 + y^2 + 2rx)^2 = 4r^2(x^2 + y^2)$$

Chú ý rằng nếu lấy trục $Oy$ đi qua tâm đường tròn cố định $\mathscr{C}$ thì phương trình đường hình tim có dạng khác (xem THTT số 316 tháng 10/2003).

### 3. Một số tính chất của đường hình tim

Từ phương trình (1) suy ra:

**a)** Chu kì của chuyển động là $2\pi$. Từ đó ta chỉ cần xét sự chuyển động của điểm $M(t)$ với $t \in [0; 2\pi]$.

**b)** Đường hình tim có một trục đối xứng (trục hoành) do đó chỉ cần xét với $t \in [0; \pi]$ rồi lấy đối xứng.

**c)** Tại các điểm ứng với $t$ bằng $\pi$, $\dfrac{\pi}{3}$, $\dfrac{5\pi}{3}$ là $E(-4r; 0)$, $D\left(\dfrac{r}{2}; \dfrac{\sqrt{3}}{2}r\right)$, $F\left(\dfrac{r}{2}; -\dfrac{\sqrt{3}}{2}r\right)$ thì tiếp tuyến song song với trục tung.

Tại các điểm $M(t)$ khác trên đường hình tim, hệ số góc của tiếp tuyến là

$$m(t) = \operatorname{tg}\dfrac{3t}{2} \quad (2)$$

Thực vậy, từ (1) ta có các biểu thức đạo hàm của hàm số $x(t)$ và $y(t)$ với $t$ thuộc $[0, \pi]$ là

$$\begin{cases} x'(t) = (\sin 2t - \sin t)2r = 4r\cos\dfrac{3t}{2}\sin\dfrac{t}{2} \\ y'(t) = (\cos t - \cos 2t)2r = 4r\sin\dfrac{3t}{2}\sin\dfrac{t}{2} \end{cases} \quad (3)$$

Áp dụng công thức $y'_x = y'_t \cdot t'_x = y'_t \cdot \dfrac{1}{x'_t}$, từ (3) suy ra (2). Với $t$ thuộc $[\pi, 2\pi]$ công thức (2) vẫn đúng.

**d)** Góc nhọn tạo bởi tiếp tuyến $Mz$ của đường hình tim tại $M(t)$ với đường thẳng $OM$ bằng một nửa góc $\widehat{xOM}$.

- Ở hình 2a: $\widehat{OMC} = \dfrac{1}{2}\widehat{xOM} = \dfrac{1}{2}t$.
- Ở hình 2b: $\widehat{OMz} = \dfrac{1}{2}\widehat{xOM} = \dfrac{1}{2}t$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/b2-hinh-2a.svg' | relative_url }}" alt="Hình 2a — Góc tạo bởi tiếp tuyến và tia OM bằng t/2">
  <figcaption>Hình 2a</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/b2-hinh-2b.svg' | relative_url }}" alt="Hình 2b — Góc tạo bởi tiếp tuyến và tia OM bằng t/2">
  <figcaption>Hình 2b</figcaption>
</figure>

**e)** Tiếp tuyến tại các điểm $M, N$ (cùng nằm trên đường thẳng đi qua $O$) vuông góc với nhau (xem hình 3).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/b2-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tiếp tuyến tại M và N vuông góc với nhau">
  <figcaption>Hình 3</figcaption>
</figure>

**f)** Với mỗi điểm $M(t)$ trên đường hình tim, luôn có hai điểm $N\left(t + \dfrac{2\pi}{3}\right)$, $P\left(t - \dfrac{2\pi}{3}\right)$ (h. 4) có tính chất:

- Tiếp tuyến tại $M, N, P$ song song với nhau.
- Diện tích tam giác $MNP$ là một số không đổi (không phụ thuộc vào $t$):

$$S_{MNP} = \dfrac{9\sqrt{3}r^2}{4}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/b2-hinh-4.svg' | relative_url }}" alt="Hình 4 — Tam giác MNP có ba tiếp tuyến song song và diện tích không đổi">
  <figcaption>Hình 4</figcaption>
</figure>

**g)** Đường hình tim là đường cong khép kín, nội tiếp trong hình chữ nhật $HIKL$ (h. 5) có chiều ngang (song song với trục hoành) là $4{,}5r$; chiều đứng (song song với trục tung) là $3\sqrt{3}r$ và

$$S_{HIKL} = \dfrac{27\sqrt{3}r^2}{2} = 6 \cdot S_{MNP}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/327/figures/b2-hinh-5.svg' | relative_url }}" alt="Hình 5 — Đường hình tim nội tiếp trong hình chữ nhật HIKL">
  <figcaption>Hình 5</figcaption>
</figure>

Các bạn có thể tham khảo thêm về đường hình tim trong *Giáo trình Toán – tập 7* của Jean Marie Monier (bản dịch tiếng Việt) – NXB Giáo dục – 1999.
