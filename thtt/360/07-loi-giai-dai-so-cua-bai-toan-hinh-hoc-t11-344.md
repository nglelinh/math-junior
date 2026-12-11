---
layout: thtt_article
title: "Lời giải đại số của bài toán hình học T11/344 (Tháng 2 năm 2006)"
slug: "07-loi-giai-dai-so-cua-bai-toan-hinh-hoc-t11-344"
section: "Phương pháp giải toán"
author: "Nguyễn Đăng Phất (Hà Nội)"
issue: 360
month: "06"
year: 2007
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/360/07-loi-giai-dai-so-cua-bai-toan-hinh-hoc-t11-344/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/photos/banner-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

> **Lời tòa soạn.** *Lời giải hình học của bài toán T11/344 đã được giới thiệu trên tạp chí Toán học và Tuổi trẻ trong số 348, tháng 6 năm 2006. Vì khuôn khổ của mục Giải bài kì trước, trong số đó chưa đề cập được lời giải đại số của bài toán này. Thể theo nguyện vọng của nhiều bạn yêu toán, Tòa soạn giới thiệu tiếp lời giải đại số của bài toán đó trong số 360 này.*

Trước hết, xin nhắc lại **bài toán T11/344**:

*Giả sử ba tam giác $A_1B_1C_1, A_2B_2C_2$ và $A_3B_3C_3$ thỏa mãn các điều kiện: $\widehat{C_1} = \widehat{C_2} = \widehat{C_3}$, $A_1B_1 = A_2B_2 = A_3B_3$ và $B_1C_1 + C_2A_2 = B_2C_2 + C_3A_3 = B_3C_3 + C_1A_1$ (*). Chứng minh rằng ba tam giác đó bằng nhau.*

### Lời giải đại số

Đặt $\widehat{C_i} = \gamma$ ($0 < \gamma < \pi$), $-2\cos\gamma = k$; $A_iB_i = c$, $B_iC_i = x_i$, $C_iA_i = y_i$ ($i = 1, 2, 3$). Áp dụng định lí cosin vào các tam giác $A_iB_iC_i$ ta có:

$$x_i^2 + y_i^2 - 2x_iy_i\cos\gamma = x_i^2 + y_i^2 + kx_iy_i = c^2 \qquad (i = 1, 2, 3) \text{ với } x_i > 0, y_i > 0.$$

Ta xem 6 số dương $x_i, y_i$ ($i = 1, 2, 3$) là các nghiệm dương của hệ phương trình sau:

$$(\mathscr{H}) \begin{cases} x_1 + y_2 = x_2 + y_3 = x_3 + y_1 = d & (*) \\ x_1^2 + y_1^2 + kx_1y_1 = x_2^2 + y_2^2 + kx_2y_2 = x_3^2 + y_3^2 + kx_3y_3 = c^2 & (**) \end{cases}$$

($c > 0, d > 0, i = 1, 2, 3$). Chúng ta sẽ chứng tỏ rằng: *Nếu hệ phương trình $(\mathscr{H})$ có nghiệm thì $x_1 = x_2 = x_3$ ($= x$) và $y_1 = y_2 = y_3$ ($= y$).*

Thật vậy, từ $(*)$ thay $y_1 = d - x_3, y_2 = d - x_1$ và $y_3 = d - x_2$ vào $(**)$. Sau khi thực hiện các phép tính rồi rút gọn ta được hệ ba phương trình sau đối với ba ẩn $x_1, x_2$ và $x_3$:

$$\begin{cases}
(kx_1 - 2x_3)d - (x_2^2 + kx_3x_1) + X = 0 \\
(kx_2 - 2x_1)d - (x_3^2 + kx_1x_2) + X = 0 \\
(kx_3 - 2x_2)d - (x_1^2 + kx_2x_3) + X = 0
\end{cases} \qquad \text{(i)}$$

trong đó $X = d^2 - c^2 + \sum_{i=1}^3 x_i^2$. Từ đó ta biểu thị được $d$ bằng ba biểu thức khác nhau:

$$d = \frac{x_1^2 + kx_2x_3 - X}{kx_3 - 2x_2} = \frac{x_2^2 + kx_3x_1 - X}{kx_1 - 2x_3} = \frac{x_3^2 + kx_1x_2 - X}{kx_2 - 2x_1} \qquad \text{(ii)}$$

(với quy ước nếu mẫu số triệt tiêu thì tử số cũng triệt tiêu). Sau đó áp dụng tính chất của dãy các tỉ số bằng nhau để khử đại lượng $X$, ta thu được $d = t_1 = t_2 = t_3$, trong đó:

$$t_1 = \frac{(x_3 - x_2)(x_3 + x_2 - kx_1)}{2(x_3 - x_1) + k(x_2 - x_1)} \qquad \text{(iii)}$$

và $t_2, t_3$ nhận được từ $t_1$ bởi hoán vị vòng quanh $1 \to 2 \to 3 \to 1$. Từ các đẳng thức $t_i = t_j$ ($i \ne j$), ta đều thu được sự triệt tiêu $f(k) = 0$, trong đó:

$$f(k) = \alpha k^2 + \beta k + \gamma \qquad \text{(iv)}$$

với $\alpha, \beta, \gamma$ là các đa thức bậc ba thuần nhất đối xứng vòng quanh:

$$\begin{cases}
\alpha = -x_2x_1^2 - x_3x_2^2 - x_1x_3^2 + 3x_1x_2x_3 & \text{(v)} \\
\beta = -2(x_1^3 + x_2^3 + x_3^3 - 3x_1x_2x_3) + \gamma & \text{(vi)} \\
\gamma = (x_1^3 + x_2^3 + x_3^3 - x_2x_1^2 - x_3x_2^2 - x_1x_3^2) + 2(x_1^3 + x_2^3 + x_3^3 - x_3x_1^2 - x_1x_2^2 - x_2x_3^2). & \text{(vii)}
\end{cases}$$

Sau vài phép biến đổi đơn giản ta thu được:

$$\begin{cases}
-\alpha = (x_2 - x_1)(x_3 - x_1)x_2 + (x_3 - x_2)^2 x_1 & \text{(v')} \\
\beta = -(x_1 + x_2 + x_3)\bigl[(x_2 - x_3)^2 + (x_3 - x_1)^2 + (x_1 - x_2)^2\bigr] + \gamma & \text{(vi')} \\
\gamma = (x_2 - x_1)\bigl[2(x_2^2 - x_1^2) + (x_3^2 - x_1^2)\bigr] + (x_3 - x_2)(2x_3^2 - x_1^2 - x_2^2). & \text{(vii')}
\end{cases}$$

Không mất tính tổng quát, giả định $0 < x_1 \le x_2 \le x_3$, lúc đó $\alpha \le 0$ và $\gamma \ge 0$, còn $\beta^2 \ge 0$. Từ đó biệt số $\Delta = \beta^2 - 4\alpha\gamma \ge 0$. Hơn nữa $\alpha = 0 \Leftrightarrow x_1 = x_2 = x_3$; $\gamma = 0 \Leftrightarrow x_1 = x_2 = x_3$, kéo theo $\beta = 0$.

Mặt khác, $\Delta = \beta^2 - 4\alpha\gamma = 0$ khi và chỉ khi $\alpha = \beta = \gamma = 0 \Leftrightarrow x_1 = x_2 = x_3$ ($= x$) kéo theo $y_1 = y_2 = y_3$ ($= y$). Nhưng $\Delta = 0$ lại là điều kiện cần và đủ để $k$ là nghiệm duy nhất của hệ $(\mathscr{H})$. Như vậy ba tam giác $A_iB_iC_i$ ($i = 1, 2, 3$) bằng nhau (đpcm). $\square$

### Chú thích bổ sung

1. Vì $k = -2\cos\gamma$ với $0 < \gamma < \pi$ nên $|k| < 2$ (tác giả ghi $-2 < k < 2$ hay $|k| < 2$). Khi $\Delta = 0 \Leftrightarrow \alpha = \beta = \gamma = 0 \Leftrightarrow x_1 = x_2 = x_3$ ($y_1 = y_2 = y_3$), $k$ có thể nhận vô số giá trị miễn là thỏa mãn điều kiện góc $\gamma$.
2. Hệ phương trình $\begin{cases} x + y = d \\ x^2 + y^2 + kxy = c^2 \end{cases}$ có nghiệm dương khi và chỉ khi:
   a) $k \le 2 - 4\left(\dfrac{d^2 - c^2}{d^2}\right)$ với $c < d$; hoặc
   b) $k \ge 2 + 4\left(\dfrac{c^2 - d^2}{d^2}\right)$ với $c > d$.
