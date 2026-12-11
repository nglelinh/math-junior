---
layout: thtt_article
title: "Khi nào nên sử dụng phương pháp đồ thị"
slug: "07-khi-nao-nen-su-dung-phuong-phap-do-thi"
section: "Dành cho các bạn chuẩn bị thi Đại học"
author: "Lê Đình Thịnh"
issue: 145
month: "9–10"
year: 1985
magazine_pages: "13–15"
lang: vi
permalink: /thtt/145/07-khi-nao-nen-su-dung-phuong-phap-do-thi/
---

Nhiều bài toán thi Đại học hay dẫn về việc khảo sát tam thức bậc hai trên một đoạn. Đối với các bài toán này ta nên dùng phương pháp đồ thị, vì dễ thấy hơn và thường tránh được tình trạng bỏ sót trường hợp như khi ta dùng phương pháp xét dấu tam thức bậc hai. Cần chú ý rằng, nếu tham số chỉ có ở hệ số tự do thì dùng đồ thị parabôn (có thể mở rộng cho trường hợp hàm bậc ba), còn khi tham số ở hệ số bậc một hay bậc hai thì nên sử dụng hàm phân thức bậc hai trên bậc một.

## Thí dụ 1 *(Đề thi năm 1984)*

*Cho phương trình*

$$\frac{\cos^6 x + \sin^6 x}{\cos^2 x - \sin^2 x} = m\operatorname{tg}2x.$$

*1) Giải phương trình khi $m = 1/4$.*  
*2) Với giá trị nào của $m$ thì phương trình có nghiệm?*

**Giải:** Năm qua nhiều bạn đi thi làm theo phương pháp xét dấu tam thức bậc hai, nên thường xét thiếu các trường hợp và dẫn đến thiếu nghiệm, và đặc biệt khi làm câu 1) thường không dám kết luận phương trình vô nghiệm. Ta sẽ giải bài này bằng phương pháp đồ thị. Trước hết ta giải câu 2) và từ đó suy ra câu 1).

Vì

$$\begin{aligned}
\cos^6 x + \sin^6 x &= \left(\frac{1 + \cos 2x}{2}\right)^3 + \left(\frac{1 - \cos 2x}{2}\right)^3 \\
&= \frac{1}{4}\left(1 + 3\cos^2 2x\right) = \frac{1}{4}\left[1 + 3(1 - \sin^2 2x)\right] = 1 - \frac{3}{4}\sin^2 2x,
\end{aligned}$$

nên ta viết phương trình dưới dạng

$$\frac{1 - \frac{3}{4}\sin^2 2x}{\cos 2x} = m\operatorname{tg}2x = m\frac{\sin 2x}{\cos 2x}.$$

Vậy cần đặt điều kiện $\cos 2x \ne 0$, và vì $\cos^2 2x + \sin^2 2x = 1$, nên suy ra $\sin 2x \ne \pm 1$. Với điều kiện ấy ta có

$$1 - \frac{3}{4}\sin^2 2x = m\sin 2x.$$

Đặt $\sin 2x = t$ và chú ý $\sin 2x \ne \pm 1$ ta có $\dfrac{3}{4}t^2 + mt - 1 = 0$.

Phương trình không có nghiệm $t = 0$ với mọi $m$. Chia 2 vế cho $t$ và chuyển vế ta được:

$$m = \frac{1 - \frac{3}{4}t^2}{t} = \frac{1}{t} - \frac{3}{4}t = y.$$

Để phương trình có nghiệm thì đường thẳng nằm ngang $y = m$ phải cắt đồ thị $y = \dfrac{1}{t} - \dfrac{3}{4}t$ trên khoảng $-1 < t < 1,\ t \ne 0$.

Ta có $y' = -\dfrac{1}{t^2} - \dfrac{3}{4} < 0\ \forall t$. Vậy $y$ luôn luôn nghịch biến. Lập bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-07-bbt-td1.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 1: y = 1/t - (3/4)t trên (-1, 1) bỏ 0">
  <figcaption>Bảng biến thiên Thí dụ 1</figcaption>
</figure>

Vì $t \ne \pm 1$, nên để phương trình có nghiệm thì $m < y_{\max} = -\dfrac{1}{4}$ hoặc $m > y_{\min} = \dfrac{1}{4}$.

Từ đó ta giải câu 1) như sau: khi $m = 1/4$ phương trình vô nghiệm.

## Thí dụ 2 *(Đề dự trữ 1978)*

*Tìm tất cả các giá trị của $m$ sao cho*

$$(x + 1)(x + 3)(x^2 + 4x + 6) \ge m \qquad \forall x.$$

**Giải:** Bất phương trình đã cho tương đương với

$$(x^2 + 4x + 3)(x^2 + 4x + 6) \ge m.$$

Đặt $t = x^2 + 4x + 3$, khi đó $t = (x + 2)^2 - 1 \ge -1\ \forall x$, và ta có $t(t + 3) \ge m\ \forall t \ge -1$.

Ký hiệu vế trái là $y = t(t + 3)$, ta có $y = t(t + 3) \ge m\ \forall t \ge -1$. Muốn vậy $m \le y_{\min}$ trên nửa khoảng $t \ge -1$. Ta lại có $y' = 2t + 3 = 0$ khi $t = -3/2$. Lập bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-08-bbt-td2.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 2: y = t(t+3) trên [-1, +∞)">
  <figcaption>Bảng biến thiên Thí dụ 2</figcaption>
</figure>

Vậy để $(x + 1)(x + 3)(x^2 + 4x + 6) \ge m\ \forall x$ cần phải có $m \le -2$.

## Thí dụ 3 *(Đề thi khối A năm 1976)*

*Với giá trị nào của $a$ thì hàm số*

$$y = \sqrt{\sin^6 x + \cos^6 x + a\sin x\cos x}$$

*được xác định $\forall x$.*

**Giải:** Để $y$ xác định $\forall x$ thì $\sin^6 x + \cos^6 x + a\sin x\cos x \ge 0\ \forall x$. Theo Thí dụ 1, ta có $\sin^6 x + \cos^6 x = 1 - \dfrac{3}{4}\sin^2 2x$, nên

$$1 - \frac{3}{4}\sin^2 2x + \frac{a}{2}\sin 2x \ge 0 \qquad \forall x.$$

Đặt $\sin 2x = t$, khi đó $-1 \le t \le 1$ và $-\dfrac{3}{4}t^2 + \dfrac{a}{2}t + 1 \ge 0\ \forall |t| \le 1$.

Vì $t = 0$ ta có $1 \ge 0$ đúng $\forall a$, nên khi $0 < t \le 1$ ta có

$$a \ge \frac{3}{2}t - \frac{2}{t} = Z, \qquad 0 < t \le 1.$$

Muốn vậy $a \ge Z_{\max}$. Lại có $Z' = \dfrac{3}{2} + \dfrac{2}{t^2} > 0\ \forall t$, nên $Z_{\max} = Z(1) = -\dfrac{1}{2}$, vậy $a \ge -\dfrac{1}{2}$.

Khi $-1 \le t < 0$ ta có $a \le \dfrac{3}{2}t - \dfrac{2}{t} = Z$, $-1 \le t < 0$. Muốn vậy $a \le Z_{\min}$. Lại có $Z' = \dfrac{3}{2} + \dfrac{2}{t^2} > 0\ \forall t \implies Z_{\min} = Z(-1) = \dfrac{1}{2}$. Vậy $a \le \dfrac{1}{2}$.

Do đó để $y$ được xác định $\forall x$ thì $-\dfrac{1}{2} \le a \le \dfrac{1}{2}$.

## Thí dụ 4

*Cho phương trình*

$$\operatorname{tg}^2 x + \operatorname{cotg}^2 x + m(\operatorname{tg}x + \operatorname{cotg}x) + 3 = 0.$$

*1) Giải phương trình khi $m = 5/2$.*  
*2) Với $m$ nào thì phương trình có nghiệm?*

**Giải:** Điều kiện $\sin x \ne 0,\ \cos x \ne 0 \implies \sin x\cos x \ne 0 \implies \sin 2x \ne 0,\ 2x \ne k\pi,\ x \ne \dfrac{k\pi}{2}$, $k$ nguyên.

Đặt $\operatorname{tg}x + \operatorname{cotg}x = t$, khi đó $|t| \ge 2$. Dấu «$=$» đạt được khi và chỉ khi $\operatorname{tg}x = \operatorname{cotg}x = \pm 1$.

Ta có $t^2 = \operatorname{tg}^2 x + \operatorname{cotg}^2 x + 2$, nên phương trình trở thành:

$$t^2 + mt + 1 = 0.$$

1) Với $m = 5/2$ ta có $t^2 + \dfrac{5}{2}t + 1 = 0 \implies t = \dfrac{-5/2 \pm 3/2}{2} \implies t_1 = -1/2$ (loại), $t_2 = -2$, do vậy $\operatorname{tg}x = -1$, $x = -\dfrac{\pi}{4} + n\pi$, $n$ nguyên. Nghiệm này thích hợp.

2) Vì $t = 0$ ta có $1 = 0$ vô lý, vậy $t = 0$ không phải là nghiệm của phương trình $\forall m$. Chia 2 vế cho $t \ne 0$ ta được:

$$m = -\frac{t^2 + 1}{t} = -t - \frac{1}{t} = y.$$

Để phương trình có nghiệm thì đường thẳng nằm ngang $y = m$ phải cắt đồ thị $y = -t - \dfrac{1}{t}$ trên miền $|t| \ge 2$. Ta có $y' = -1 + \dfrac{1}{t^2} = 0 \implies -t^2 + 1 = 0 \implies t = \pm 1$.

Lập bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-09-bbt-td4.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 4: y = -t - 1/t trên |t| >= 2">
  <figcaption>Bảng biến thiên Thí dụ 4</figcaption>
</figure>

Vậy để phương trình có nghiệm thì $m \ge \dfrac{5}{2}$ hoặc $m \le -\dfrac{5}{2}$.

## Thí dụ 5

*Cho phương trình*

$$\sin^4 x + (\sin x - 1)^4 = m.$$

*1) Giải phương trình khi $m = 1/8$.* *(Bản in gốc ghi nhầm $1/2$ ở đề, lời giải dùng $m = 1/8$.)*  
*2) Với $m$ nào thì phương trình có nghiệm?*

**Giải:** Đặt $\sin x = t + 1/2$, khi đó $\sin x - 1 = t - 1/2$ (và $-\dfrac{3}{2} \le t \le \dfrac{1}{2}$). Vậy:

$$m = \left(t + \frac{1}{2}\right)^4 + \left(t - \frac{1}{2}\right)^4 = 2t^4 + 3t^2 + \frac{1}{8}.$$

1) Khi $m = 1/8$ ta có $2t^4 + 3t^2 = 0$, $t^2(2t^2 + 3) = 0$. Vì $2t^2 + 3 > 0$ nên $t^2 = 0,\ t = 0,\ \sin x = 1/2$:

$$x = \frac{\pi}{6} + 2k_1\pi, \qquad x = \frac{5\pi}{6} + 2k_2\pi \qquad (k_1, k_2 \text{ nguyên}).$$

2) Đặt $t^2 = T$, khi đó $0 \le T \le 9/4$ và $m = 2T^2 + 3T + 1/8 = y$.

Để phương trình này có nghiệm phải có $y_{\min} \le m \le y_{\max}$. Ta có $y' = 4T + 3 = 0 \implies T = -3/4$. Lập bảng biến thiên:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/145/figures/fig-10-bbt-td5.svg' | relative_url }}" alt="Bảng biến thiên Thí dụ 5: y = 2T^2 + 3T + 1/8 trên [0, 9/4]">
  <figcaption>Bảng biến thiên Thí dụ 5</figcaption>
</figure>

Vậy để phương trình có nghiệm cần phải có $\dfrac{1}{8} \le m \le 17$.

**Chú ý:** Nếu phương trình có dạng $(f(x) + a)^4 + (f(x) - b)^4 = c$ thì đổi biến $f(x) + a = t + \alpha$, $f(x) - b = t - \alpha \implies \alpha = (a + b)/2$ để đưa về dạng phương trình đối xứng và sau đó khai triển số mũ ta được phương trình trùng phương. Khi xét phương trình trùng phương thì đổi số mới $t^2 = T \ge 0$ nên việc xét tam thức đơn giản hơn nhiều. Ở Thí dụ 5 ta có $a = 0,\ b = 1$, nên $\alpha = 1/2$.

## Bài tập tự giải

Cuối cùng mời các bạn tự giải một số bài tập sau đây:

1. *(Đề thi năm 1978)*
   - 1) Chứng minh rằng nếu $|m| \le \sqrt{24}$ thì $\cos 2x + m\cos x + 4 \ge 0\ \forall x$.
   - 2) Hãy tìm tất cả các giá trị của $m$ để $\cos 2x + m\cos x + 4 \ge 0\ \forall x$.
2. Với $m$ nào thì phương trình $\sin 3x - \sin 2x = m\sin x$ có nghiệm $x \ne k\pi$, $k$ nguyên.
3. Cho phương trình $\cos^4 x + (1 - \cos x)^4 = m$.
   - 1) Giải phương trình khi $m = 17$.
   - 2) Với $m$ nào thì phương trình vô nghiệm.
4. Tìm tất cả các giá trị của $m$ để đồ thị hàm $y = x^4 + mx^3 + mx^2 + mx + 1$ không cắt trục hoành.
