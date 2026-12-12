---
layout: thtt_article
title: "Ứng dụng của dãy số vào hình học"
slug: 12-ung-dung-cua-day-so-vao-hinh-hoc
section: "Diễn đàn dạy học Toán"
author: "Nguyễn Thành Nhân (GV THPT chuyên Hùng Vương, Bình Dương)"
issue: 468
month: "06"
year: 2016
magazine_pages: "34–37"
pages: [36, 37, 38, 39]
lang: vi
permalink: /thtt/468/12-ung-dung-cua-day-so-vao-hinh-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/photos/header-dien-dan-dht.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Giới hạn của dãy số là một nội dung rất quan trọng trong phần giải tích của chương trình toán phổ thông. Chủ đề dãy số thường xuất hiện trong các đề thi học sinh giỏi. Tuy nhiên việc ứng dụng của dãy số vào giải bài toán hình học thì rất ít gặp. Trong bài viết này ta tìm hiểu một vài ứng dụng của giới hạn dãy số để giải quyết một số bài toán hình học.

---

### Bài toán 1
*Chứng minh rằng trong một tam giác, ba đường trung tuyến luôn đồng quy tại một điểm và điểm đó chia đường trung tuyến theo tỉ lệ $2:1$.*

**Lời giải.**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/day-so-hinh-1.svg' | relative_url }}" alt="Hình 1 — Giả sử các trung tuyến không đồng quy tạo tam giác PQR">
  <figcaption>Hình 1</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/day-so-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tam giác trung bình A1B1C1 và các trung điểm A2, B2, C2">
  <figcaption>Hình 2</figcaption>
</figure>

Giả sử các trung tuyến $AA_1;\; BB_1;\; CC_1$ không đồng quy. Khi đó chúng sẽ đôi một cắt nhau tại $P, Q, R$ (h.1). $\triangle PQR$ khi đó nằm trong $\triangle ABC$.

Gọi $A_2, B_2, C_2$ lần lượt là giao điểm của các trung tuyến $AA_1;\; BB_1;\; CC_1$ với các đường trung bình $B_1C_1;\; C_1A_1;\; A_1B_1$ (h.2).

Sử dụng định lý Thales ta cũng chứng minh được $A_2; B_2; C_2$ lần lượt là trung điểm của $B_1C_1;\; C_1A_1;\; A_1B_1$. Do đó $A_1A_2;\; B_1B_2;\; C_1C_2$ lại là các trung tuyến của $\triangle A_1B_1C_1$. Nên đường trung tuyến của hai tam giác $ABC$ và $A_1B_1C_1$ trùng nhau.

Vì vậy $\triangle PQR$ nằm trong $\triangle A_1B_1C_1$. Ta lặp lại quá trình trên sẽ tạo ra được dãy các tam giác $\{A_nB_nC_n\}_n$ luôn chứa $\triangle PQR$. Theo tính chất độ dài đường trung bình của tam giác ta thu được

$$A_nB_n = \frac{1}{2^n}AB;\quad B_nC_n = \frac{1}{2^n}BC;\quad C_nA_n = \frac{1}{2^n}CA.$$

Theo tính chất tỉ số diện tích của hai tam giác đồng dạng (bằng bình phương tỉ số độ dài) ta có $S_{A_nB_nC_n} = \dfrac{1}{4^n}S_{ABC}$. Cho $n \to +\infty$ ta được $S_{A_nB_nC_n} \to 0$. Điều này chứng tỏ từ một chỉ số $n$ nào đó trở đi thì $\triangle A_nB_nC_n$ nằm trong $\triangle PQR$. Điều này mâu thuẫn với cách xây dựng dãy $\{A_n, B_n, C_n\}_n$ ở trên. Do đó ba đường trung tuyến phải đồng quy tại điểm $G$.

Ta chứng minh điểm $G$ chia độ dài đoạn $AA_1$ theo tỉ lệ $2:1$. Thật vậy đặt $AA_1 = m$. Khi đó

$$AG = AA_2 + A_2A_4 + A_4A_6 + \dots = \frac{m}{2} + \frac{m}{8} + \frac{m}{32} + \dots = \frac{\dfrac{m}{2}}{1 - \dfrac{1}{4}} = \frac{2}{3}m \quad (\text{đpcm}).$$

---

### Bài toán tổng quát
*Ta gọi trung tuyến của một $n$-giác là đoạn thẳng nối các đỉnh của $n$-giác đến trọng tâm của các $(n-1)$-giác được tạo bởi $n-1$ đỉnh còn lại. Chứng minh rằng các trung tuyến đó đồng quy tại một điểm và điểm này chia các trung tuyến theo tỉ số $(n-1):n$.*

**Lời giải.** Với $n = 3$ thì ta hiểu trọng tâm của một đoạn thẳng chính là trung điểm của cạnh đó. Theo *Bài toán 1* ở trên ta đã chứng minh được các trung tuyến của tam giác đồng quy tại trọng tâm $G$ của nó và điểm $G$ chia các trung tuyến theo tỉ số $2:1$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/day-so-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tứ giác A1A2A3A4 và trọng tâm O">
  <figcaption>Hình 3</figcaption>
</figure>

Với $n = 4$, ta xét tứ giác $A_1A_2A_3A_4$ (h.3). Ta gọi $S$ là trung điểm $A_1A_2$. $O_1, O_2$ lần lượt là trọng tâm của các tam giác $A_1A_2A_3;\; A_1A_2A_4$. Gọi $O$ là giao điểm của $A_3O_2$ và $A_4O_1$. Áp dụng tính chất trọng tâm và định lý Thales ta có $O_1O_2 \parallel A_3A_4$ và $\dfrac{O_1O_2}{A_3A_4} = \dfrac{1}{3}$. $\triangle OO_2O_1 \sim \triangle OA_3A_4$, nên $\dfrac{OA_4}{O_1O_4} = \dfrac{3}{4}$. Như vậy khẳng định đúng với $n = 4$.

Giả sử khẳng định đúng với $n = k - 1$. Nghĩa là các trung tuyến của $(k - 1)$-giác đồng quy tại điểm $O$ và điểm này chia mỗi trung tuyến theo tỉ lệ $(k - 2) : (k - 1)$. Ta cần chứng minh khẳng định đúng với $n = k$, hay các trung tuyến của $k$-giác đồng quy tại $O$ và $O$ chia mỗi trung tuyến theo tỷ lệ $(k - 1) : k$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/day-so-hinh-4.svg' | relative_url }}" alt="Hình 4 — Đa giác A1A2...Ak và trọng tâm O">
  <figcaption>Hình 4</figcaption>
</figure>

Thật vậy, gọi $S$ là trọng tâm của $(k - 2)$-giác $A_1A_2A_3\dots A_{k-2}$ (h.4). Khi đó theo định nghĩa thì $SA_{k-1}, SA_k$ là các trung tuyến của $(k - 1)$-giác $A_1A_2A_3\dots A_{k-1}$ và $A_1A_2A_3\dots A_{k-2}A_k$. Gọi $O_{k-1}, O_k$ theo thứ tự là trọng tâm của hai đa giác trên. Theo giả thiết quy nạp ta có $\dfrac{SA_{k-1}}{SO_k} = \dfrac{SA_k}{SO_{k-1}} = \dfrac{k - 1}{k - 2}$. Theo định lý Thales suy ra $O_{k-1}O_k \parallel A_{k-1}A_k$. Gọi $O$ là giao điểm của $A_{k-1}O_{k-1}$ và $A_kO_k$ (đều là các trung tuyến).

Từ $\triangle OO_{k-1}O_k \sim \triangle OA_{k-1}A_k$ ta có $\dfrac{OA_{k-1}}{OO_{k-1}} = \dfrac{OA_k}{OO_k} = \dfrac{k - 1}{k}$. Khẳng định được chứng minh.

---

### Bài toán 2
*Trong đường tròn bán kính đơn vị cho trước ta nội tiếp một hình vuông, trong hình vuông mới ta lại nội tiếp một đường tròn, trong đường tròn này ta nội tiếp một bát giác đều, trong bát giác đều ta nội tiếp một đường tròn thứ ba, trong đường tròn này ta nội tiếp một hình $16$ cạnh đều. Quá trình được tiếp tục theo quy luật là trong đường tròn thứ $n$ ta nội tiếp một đa giác đều $2^{n+1}$ cạnh ($n \in \mathbb{N}^*,\; n \ge 2$). Gọi $R_n$ là bán kính của đường tròn thứ $n$. Tính $\lim\limits_{n \to +\infty} R_n$.*

**Lời giải.** Để lời giải được tổng quát, gọi $R$ là bán kính đường tròn ban đầu. Ta có cạnh hình vuông là $\sqrt{2}R$. Hình tròn thứ hai có bán kính là $\dfrac{R}{\sqrt{2}} = R\cos\dfrac{\pi}{4}$. Tương tự đường tròn thứ ba có bán kính là $R\cos\dfrac{\pi}{4}\cos\dfrac{\pi}{8} = R\cos\dfrac{\pi}{2^2}\cdot\cos\dfrac{\pi}{2^3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/day-so-hinh-5.svg' | relative_url }}" alt="Hình 5 — Các đường tròn và đa giác đều nội tiếp liên tiếp">
  <figcaption>Hình 5</figcaption>
</figure>

Ta dự đoán đường tròn thứ $n$ có bán kính là

$$R_n = R\cos\frac{\pi}{2^2}\cdot\cos\frac{\pi}{2^3}\cdots\cos\frac{\pi}{2^n}, \quad n \in \mathbb{N}^*,\; n \ge 2. \quad (1)$$

Ta chứng minh nhận định $(1)$ bằng phương pháp quy nạp. Với $n = 2$ khẳng định đúng, vì bán kính đường tròn thứ hai là $\dfrac{R}{\sqrt{2}} = R\cos\dfrac{\pi}{4}$.

Giả sử bán kính đường tròn thứ $k$ ($k \ge 2$) là $R_k = R\cos\dfrac{\pi}{2^2}\cdot\cos\dfrac{\pi}{2^3}\cdots\cos\dfrac{\pi}{2^k}$. Bán kính đường tròn thứ $k + 1$ sẽ ứng với cạnh góc vuông của tam giác vuông có góc ở tâm bằng $\dfrac{\pi}{2^{k+1}}$ và cạnh huyền là $R_k$. Do đó ta tính được cạnh góc vuông chính là

$$R_{k+1} = R_k \cdot \cos\frac{\pi}{2^{k+1}} = \left(R\cos\frac{\pi}{2^2}\cdot\cos\frac{\pi}{2^3}\cdots\cos\frac{\pi}{2^k}\right)\cdot\cos\frac{\pi}{2^{k+1}}.$$

Khẳng định $(1)$ được chứng minh. Mặt khác

$$R_n = R\cos\frac{\pi}{2^2}\cdot\cos\frac{\pi}{2^3}\cdots\cos\frac{\pi}{2^n} \Leftrightarrow R_n \sin\frac{\pi}{2^n} = R\cos\frac{\pi}{2^2}\cdot\cos\frac{\pi}{2^3}\cdots\cos\frac{\pi}{2^n}\cdot\sin\frac{\pi}{2^n}.$$

Sử dụng công thức nhân đôi $n - 1$ lần bên vế phải và $R = 1$ ta thu được $R_n\sin\dfrac{\pi}{2^n} = \dfrac{1}{2^{n-1}}\sin\dfrac{\pi}{2} = \dfrac{1}{2^{n-1}}$.

Từ đó

$$R_n = \frac{\dfrac{1}{2^{n-1}}}{\sin\dfrac{\pi}{2^n}} = \left(\frac{\dfrac{\pi}{2^n}}{\sin\dfrac{\pi}{2^n}}\right)\cdot\frac{2}{\pi}.$$

Từ $\lim\limits_{x \to 0}\dfrac{\sin x}{x} = 1$, tìm được $\lim\limits_{n \to +\infty} R_n = \dfrac{2}{\pi}$.

---

### Bài toán 3
*Cho đường tròn ngoại tiếp $\triangle A_1B_1C_1$. Các đường phân giác của các góc trong của $\triangle A_1B_1C_1$ lần lượt cắt đường tròn ngoại tiếp tại các điểm $A_2, B_2, C_2$. Những đường phân giác góc trong của tam giác $\triangle A_2B_2C_2$ lại cắt đường tròn lần lượt tại $A_3, B_3, C_3$... Quá trình cứ thế tiếp tục. Chứng minh rằng $\triangle A_nB_nC_n$ tiến tới một tam giác đều khi $n$ tiến ra vô tận.*

**Lời giải.** (h.6) Cần chứng minh $\lim\limits_{n \to +\infty} A_n = \lim\limits_{n \to +\infty} B_n = \lim\limits_{n \to +\infty} C_n = \dfrac{\pi}{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/day-so-hinh-6.svg' | relative_url }}" alt="Hình 6 — Dãy tam giác tạo bởi các đường phân giác nội tiếp đường tròn">
  <figcaption>Hình 6</figcaption>
</figure>

Ta có

$$\widehat{A_{n+1}} = \widehat{B_{n+1}A_{n+1}C_{n+1}} = \widehat{B_{n+1}A_{n+1}A_n} + \widehat{A_nA_{n+1}C_{n+1}}$$

$$= \widehat{B_{n+1}B_nA_n} + \widehat{A_nC_nC_{n+1}} = \frac{\widehat{B_n}}{2} + \frac{\widehat{C_n}}{2} = \frac{\pi}{2} - \frac{\widehat{A_n}}{2}.$$

Vậy $\widehat{A_{n+1}} = \dfrac{\pi}{2} - \dfrac{\widehat{A_n}}{2},\; \forall n \in \mathbb{N}^*$. Do đó

$$\widehat{A_2} = \frac{\pi}{2} - \frac{\widehat{A_1}}{2},\quad \widehat{A_3} = \frac{\pi}{2} - \frac{\widehat{A_2}}{2},\quad \dots,\quad \widehat{A_{k+1}} = \frac{\pi}{2} - \frac{\widehat{A_k}}{2}. \quad (*)$$

Nhân lần lượt các đẳng thức trong hệ $(*)$ với $\left(-\dfrac{1}{2}\right)^{k-1};\; \left(-\dfrac{1}{2}\right)^{k-2};\; \dots;\; \left(-\dfrac{1}{2}\right)^0$ rồi cộng vế theo vế được

$$\widehat{A_{k+1}} = \frac{\pi}{2}\left(1 - \frac{1}{2} + \frac{1}{4} - \dots + \left(-\frac{1}{2}\right)^{k-1}\right) + \widehat{A_1}\left(-\frac{1}{2}\right)^k$$

$$= \frac{\pi}{2}\cdot\frac{1 - \left(-\dfrac{1}{2}\right)^k}{1 + \dfrac{1}{2}} + \widehat{A_1}\left(-\frac{1}{2}\right)^k.$$

Cho $k \to +\infty$ ta thu được $\widehat{A_{k+1}} \to \dfrac{\pi}{3}$. Tương tự $\widehat{B_{n+1}} \to \dfrac{\pi}{3};\; \widehat{C_{n+1}} \to \dfrac{\pi}{3}$.

---

### Bài toán 4
*Cho $\triangle ABC$ vuông tại $A$ và điểm $P$ bất kỳ. Dựng điểm $A_1$ là trung điểm $PA$, $B_1$ là trung điểm $A_1B$, $C_1$ là trung điểm $B_1C$. Ta nhận được tam giác $A_1B_1C_1$. Tiếp tục quá trình bằng cách thay $A_1$ vào vai trò của $P$, ta nhận được $\triangle A_2B_2C_2$, ở đây $A_2, B_2, C_2$ là các trung điểm của $A_1A, A_2B, B_2C$,... Chứng minh rằng dãy điểm $A_n, B_n, C_n$ có giới hạn là $A_0, B_0, C_0$ mà vị trí của chúng không phụ thuộc vào vị trí điểm $P$ ban đầu và $S_{ABC} = 4S_{A_0B_0C_0}$.*

**Lời giải.** (h.7) Chọn hệ trục $Oxy$ sao cho $A \equiv O,\; B \in Oy,\; C \in Ox$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/day-so-hinh-7.svg' | relative_url }}" alt="Hình 7 — Hệ trục tọa độ Oxy cho Bài toán 4">
  <figcaption>Hình 7</figcaption>
</figure>

Đặt $a = AB,\; b = AC$. Khi đó $A(0; 0);\; B(0; a);\; C(b; 0)$ và $P(x; y)$. Theo cách dựng trên ta xây dựng được dãy tọa độ các điểm như sau:

$$A_1\!\left(\frac{x}{2}; \frac{y}{2}\right);\quad B_1\!\left(\frac{x}{4}; \frac{y}{4} + \frac{a}{2}\right);\quad C_1\!\left(\frac{b}{2} + \frac{x}{8}; \frac{y}{8} + \frac{a}{4}\right);$$

$$A_2\!\left(\frac{x}{4}; \frac{y}{4}\right);\quad B_2\!\left(\frac{x}{8}; \frac{y}{8} + \frac{a}{2}\right);\quad C_2\!\left(\frac{b}{2} + \frac{x}{16}; \frac{y}{16} + \frac{a}{4}\right)\dots$$

Quá trình tiếp tục một cách tương tự ta thu được dãy với số hạng tổng quát

$$A_n\!\left(\frac{x}{2^n}; \frac{y}{2^n}\right);\quad B_n\!\left(\frac{x}{2^{n+1}}; \frac{y}{2^{n+1}} + \frac{a}{2}\right);\quad C_n\!\left(\frac{b}{2} + \frac{x}{2^{n+2}}; \frac{y}{2^{n+2}} + \frac{a}{4}\right).$$

Bằng kỹ thuật tính giới hạn ta thu được dãy $\{A_n, B_n, C_n\}$ có giới hạn là $\{A_0, B_0, C_0\}$ với $A_0(0; 0);\; B_0\!\left(0; \dfrac{a}{2}\right);\; C_0\!\left(\dfrac{b}{2}; \dfrac{a}{4}\right)$ không phụ thuộc $(x; y)$, tức là không phụ thuộc vị trí điểm $P$. Ta cũng dễ dàng chứng minh được $S_{A_0B_0C_0} = \dfrac{1}{4}S_{ABC}$.

---

### Bài toán 5
*Cho $\triangle ABC$ vuông cân tại $C$. Ta dựng các điểm $P_0 \equiv A$, $P_1$ là trung điểm $BC$, $P_{2k}$ là trung điểm của $AP_{2k-1}$ và $P_{2k+1}$ là trung điểm của $BP_{2k}$ với $k = 1, 2, 3, \dots$ Chứng minh rằng các giới hạn $M, N$ của dãy $\{P_{2k}\}$ và $\{P_{2k+1}\}$, $k = 1, 2, 3, \dots$, nằm trên cạnh huyền của tam giác $ABC$.*

**Lời giải.** Ta chọn hệ trục $Oxy$ sao cho $C(0; 0);\; A(1; 0);\; B(0; 1)$ (h.8). Ta ký hiệu $(x_n; y_n)$ là tọa độ các điểm $P_n$ với $n = 0, 1, 2, \dots$ Từ công thức tính tọa độ trung điểm ta có

$$x_0 = 1,\; y_0 = 0,\; x_1 = 0,\; y_1 = \frac{1}{2}$$

$$x_{2k} = \frac{1 + x_{2k-1}}{2},\; y_{2k} = \frac{y_{2k-1}}{2}, \qquad x_{2k+1} = \frac{x_{2k}}{2},\; y_{2k+1} = \frac{1 + y_{2k}}{2}, \quad \text{với } k = 1, 2, 3, \dots$$

Từ đó tính được tọa độ $(x_n; y_n)$ như sau:

$$x_2 = \frac{1}{2},\; x_3 = \frac{1}{4},\; x_4 = \frac{1}{2}\left(1 + \frac{1}{4}\right),\; x_5 = \frac{1}{4}\left(1 + \frac{1}{4}\right),$$

$$x_6 = \frac{1}{2}\left(1 + \frac{1}{4} + \frac{1}{4^2}\right),\; x_7 = \frac{1}{4}\left(1 + \frac{1}{4} + \frac{1}{4^2}\right).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/468/figures/day-so-hinh-8.svg' | relative_url }}" alt="Hình 8 — Tam giác vuông cân ABC và dãy điểm Pn">
  <figcaption>Hình 8</figcaption>
</figure>

Bằng quy nạp thu được

$$x_{2k} = \frac{1}{2}\left(1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^{k-1}}\right);\quad x_{2k+1} = \frac{1}{4}\left(1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^{k-1}}\right),\quad k = 1, 2, 3, \dots$$

Ta chứng minh khẳng định trên đúng. Thật vậy giả sử khẳng định trên đúng tới $n = k \ge 1$. Khi đó

$$x_{2(k+1)} = \frac{1 + x_{2k+1}}{2} = \frac{1}{2}\left(1 + \frac{1}{4}\left(1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^{k-1}}\right)\right) = \frac{1}{2}\left(1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^k}\right)$$

$$x_{2(k+1)+1} = \frac{x_{2(k+1)}}{2} = \frac{1}{4}\left(1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^k}\right).$$

Khẳng định đúng với $n = k + 1$. Tương tự ta cũng xây dựng được

$$y_{2k} = \frac{1}{4}\left(1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^{k-1}}\right);\quad y_{2k+1} = \frac{1}{2}\left(1 + \frac{1}{4} + \frac{1}{4^2} + \dots + \frac{1}{4^{k-1}}\right),\quad k = 1, 2, 3, \dots$$

Bằng kĩ thuật giới hạn thu được

$$\lim_{k \to +\infty} x_{2k} = \frac{1}{2}\cdot\frac{1}{1 - \dfrac{1}{4}} = \frac{2}{3}, \qquad \lim_{k \to +\infty} y_{2k} = \frac{1}{4}\cdot\frac{1}{1 - \dfrac{1}{4}} = \frac{1}{3},$$

suy ra $M\!\left(\dfrac{2}{3}; \dfrac{1}{3}\right)$. Tương tự $\lim\limits_{k \to +\infty} x_{2k+1} = \dfrac{1}{3},\; \lim\limits_{k \to +\infty} y_{2k+1} = \dfrac{2}{3}$, suy ra $N\!\left(\dfrac{1}{3}; \dfrac{2}{3}\right)$. Ta có $M\!\left(\dfrac{2}{3}; \dfrac{1}{3}\right),\; N\!\left(\dfrac{1}{3}; \dfrac{2}{3}\right)$ lần lượt là giới hạn của các dãy $\{P_{2k}\},\; \{P_{2k+1}\}$. Dễ dàng chứng minh được tọa độ các điểm $M, N$ thỏa mãn phương trình cạnh huyền $AB$.

---

## BÀI TẬP ĐỀ NGHỊ

1. Cho $\triangle ABC$ với diện tích $S$ và chu vi $2p$ nội tiếp trong đường tròn bán kính $R$. Kéo dài đường phân giác trong của $\triangle ABC$ cắt đường tròn tương ứng tại các điểm $A_1, B_1, C_1$ sao cho $S_1$ là diện tích của tam giác $A_1B_1C_1$. Kéo dài những đường phân giác trong của $\triangle A_1B_1C_1$ cắt đường tròn tương ứng tại các điểm $A_2, B_2, C_2$ và $S_2$ là diện tích $\triangle A_2B_2C_2$. Tiếp tục như vậy ta dựng được dãy tam giác $(A_nB_nC_n)$ với diện tích tương ứng là dãy $(S_n)$ và nửa chu vi tương ứng là dãy $(p_n)$. Chứng minh rằng dãy $(S_n), (p_n)$ đều không giảm và bị chặn trên. Tính $\lim S_n,\; \lim p_n$.

2. Trong một hình tròn bán kính $R$ ta nội tiếp một hình vuông. Trong hình vuông này ta lại nội tiếp một hình tròn khác, trong hình tròn mới này ta lại nội tiếp thêm một hình vuông nữa,... Quá trình được lặp lại vô hạn lần. Hãy tính tổng diện tích của vô hạn các đường tròn nói trên.

3. Cho $\triangle ABC$ không đều ngoại tiếp đường tròn. Những tiếp điểm tạo ra tam giác thứ hai. Trong tam giác thứ hai lại nội tiếp một đường tròn và các tiếp điểm tạo ra tam giác thứ ba. Quá trình cứ thế tiếp tục đến vô hạn lần. Có tồn tại hay không cặp tam giác bất kỳ trong dãy các tam giác vừa được tạo ra đồng dạng với nhau?

4. Cho $\triangle A_0B_0C_0$. Chọn điểm $P$ bất kỳ trong tam giác và hạ từ $P$ những đường vuông góc xuống các cạnh của $\triangle A_0B_0C_0$ như sau $PA_1 \perp B_0C_0;\; PB_1 \perp A_0C_0;\; PC_1 \perp A_0B_0$. Nối các điểm $A_1; B_1; C_1$ tạo ra $\triangle A_1B_1C_1$. Từ $P$ tiếp tục hạ $PA_2 \perp B_1C_1;\; PB_2 \perp A_1C_1;\; PC_2 \perp A_1B_1$. Quá trình cứ thế được tiếp tục. Hỏi trong dãy các tam giác $\{A_nB_nC_n\}_n$ có tồn tại tam giác đồng dạng với tam giác ban đầu không?

5. Cho $\triangle ABC$ có diện tích $S$, gọi $A_1, B_1, C_1$ lần lượt là các điểm đối xứng của $A$ qua $B$, của $B$ qua $C$, của $C$ qua $A$. Ta lặp lại quá trình này sau $n$ lần và đạt đến $\triangle A_nB_nC_n$. Gọi $S_n$ là diện tích của $\triangle A_nB_nC_n$. Tính $\lim S_n$.

6. Cho $M_1$ là một điểm bất kỳ trên cạnh $AC$ của $\triangle ABC$, $M_1N_1 \parallel BC$ và điểm $N_1$ nằm trên cạnh $AB$, $N_1P_1 \parallel AC$, $P_1$ nằm trên $BC$, $P_1M_2 \parallel BC$ *(lưu ý: theo chu trình chuẩn $P_1M_2 \parallel AB$)*. Quá trình cứ thế được tiếp tục. Hỏi có tồn tại giới hạn của các dãy $\{M_n\}; \{N_n\}; \{P_n\}$ hay không? Tức là các điểm $\{M_n\}; \{N_n\}; \{P_n\}$ hội tụ về các điểm $\{M_0\}; \{N_0\}; \{P_0\}$ cố định.
