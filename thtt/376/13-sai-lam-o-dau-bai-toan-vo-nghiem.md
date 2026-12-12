---
layout: thtt_article
title: "Bài toán vô nghiệm? & Giải đáp «Phương trình có nghiệm duy nhất?»"
slug: "13-sai-lam-o-dau-bai-toan-vo-nghiem"
section: "Sai lầm ở đâu?"
author: "Lê Quốc Hán (Nghệ An), Phạm Thị Thành (Hà Nội)"
issue: 376
month: "10"
year: 2008
magazine_pages: "30"
pages: "30"
lang: vi
permalink: /thtt/376/13-sai-lam-o-dau-bai-toan-vo-nghiem/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/photos/muc-sai-lam-o-dau.webp' | relative_url }}" alt="Chuyên mục Sai lầm ở đâu?">
</figure>

## Bài toán vô nghiệm?

Một bài toán hình học không gian có nội dung: *Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Lấy hai điểm $M$ và $N$ theo thứ tự trên $AC$ và $A'B$ sao cho $AM = A'N = t$ ($0 \le t \le a\sqrt{2}$). Tìm giá trị nhỏ nhất của $MN$ khi $M$ và $N$ lần lượt chuyển động trên $AC$ và $A'B$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/376/figures/13-hinh-1.svg' | relative_url }}" alt="Hình lập phương ABCD.A'B'C'D' với hệ trục tọa độ Oxyz tại B'">
  <figcaption>Hình vẽ hệ trục tọa độ Oxyz gắn với hình lập phương</figcaption>
</figure>

Một học sinh đã giải bài toán trên bằng phương pháp tọa độ như sau:

Lập hệ trục tọa độ Descartes vuông góc $Oxyz$ sao cho $O \equiv B'$, trục $Ox$ chứa $A'$, trục $Oy$ chứa $C'$ và trục $Oz$ chứa $B$. Khi đó $A(a; 0; a)$, $C(0; a; a)$, $A'(a; 0; 0)$, $B(0; 0; a)$, $M\left(a - \dfrac{t}{\sqrt{2}}; \dfrac{t}{\sqrt{2}}; a\right)$, $N\left(a - \dfrac{t}{\sqrt{2}}; 0; \dfrac{t}{\sqrt{2}}\right)$, nên $\overrightarrow{AC} = (-a; a; 0)$, $\overrightarrow{A'B} = (-a; 0; a)$, $\overrightarrow{MN} = \left(0; -\dfrac{t}{\sqrt{2}}; \dfrac{t}{\sqrt{2}} - a\right)$.

Do $MN$ nhỏ nhất khi và chỉ khi $MN$ là đường vuông góc chung của $AC$ và $A'B$, nên

$$\begin{cases} \overrightarrow{MN} \cdot \overrightarrow{AC} = 0 \\ \overrightarrow{MN} \cdot \overrightarrow{A'B} = 0 \end{cases} \Leftrightarrow \begin{cases} -\dfrac{at}{\sqrt{2}} = 0 \\ a\left(\dfrac{t}{\sqrt{2}} - a\right) = 0. \end{cases}$$

Ta thấy hệ này vô nghiệm. Vậy giá trị nhỏ nhất của $MN$ không tồn tại. Bạn hãy cho biết ý kiến của mình về lời giải trên. Còn cách giải của bạn thế nào? *(Lê Quốc Hán, Nghệ An)*

## Giải đáp: Phương trình có nghiệm duy nhất?
*(Đề đăng trên THTT số 373, tháng 7.2008)*

Nhiều bạn đã nhận xét đúng rằng lời giải phạm sai lầm ở những điểm sau:
- Điều kiện xác định $x > -10$ là chưa chặt chẽ; cần $x + 10 > 0$ và $x^2 > 0$, tức là $x > -10$ và $x \ne 0$.
- Phép biến đổi $(1) \Leftrightarrow \lg(x + 10) + \lg x = 2 - \lg 4$ là sai vì $2\lg 4 = \lg 16$, còn $2 - \lg 4 = \lg 25$. Hơn nữa $\dfrac{1}{2}\lg x^2 = \lg x$ chỉ đúng khi $x > 0$ (đúng ra phải là $\lg |x|$).

**Lời giải đúng:** Với điều kiện $x > -10$ và $x \ne 0$:

$$(1) \Leftrightarrow \lg(x + 10) + \lg|x| = \lg 16 \Leftrightarrow (x + 10)|x| = 16. \qquad (2)$$

- Nếu $x > 0$: $(2) \Leftrightarrow x^2 + 10x - 16 = 0 \Leftrightarrow x = -5 + \sqrt{41}$ (thỏa mãn).
- Nếu $-10 < x < 0$: $(2) \Leftrightarrow -x(x + 10) = 16 \Leftrightarrow x^2 + 10x + 16 = 0 \Leftrightarrow x = -2$ hoặc $x = -8$ (thỏa mãn).

Vậy phương trình đã cho có **ba nghiệm**: $x = -5 + \sqrt{41}$, $x = -2$, $x = -8$. *(Phạm Thị Thành, Hà Nội — chúc mừng các bạn có lời giải đúng và bình luận hay đến từ Vĩnh Phúc, Hà Nam, Thanh Hóa, An Giang, Bình Phước, Bà Rịa – Vũng Tàu, Đồng Nai).*
