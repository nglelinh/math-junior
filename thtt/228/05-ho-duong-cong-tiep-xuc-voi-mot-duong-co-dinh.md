---
layout: thtt_article
title: "Họ đường cong tiếp xúc với một đường cố định"
slug: "05-ho-duong-cong-tiep-xuc-voi-mot-duong-co-dinh"
section: "Dành cho các bạn chuẩn bị thi vào Đại học"
author: "Trần Phương"
issue: 228
month: "06"
year: 1996
magazine_pages: "12–14, 9"
pages: "12–14, 9"
lang: vi
permalink: /thtt/228/05-ho-duong-cong-tiep-xuc-voi-mot-duong-co-dinh/
---

Trong các kì thi tuyển sinh vào Đại học và trong Bộ đề Toán ta thường gặp dạng toán sau đây:

> *"Chứng minh họ đường cong $(C_m)$ có phương trình $y = f(x, m)$ luôn tiếp xúc với một đường $(D)$ cố định."*

Có 4 phương pháp để giải dạng toán này:

## Bốn phương pháp giải

### 1. Phương pháp nghiệm kép
Giả sử họ đường cong $(C_m)$ tiếp xúc với đường $(D)$ có phương trình $y = g(x)$. Khi đó trong phạm vi chương trình phổ thông, bài toán được thỏa mãn $\Leftrightarrow f(x, m) = g(x)$ có nghiệm kép $\forall m$. Từ điều kiện này ta sẽ tìm được $g(x)$.

### 2. Phương pháp tìm điểm cố định
- *Bước 1:* Tìm điểm cố định (nếu có) $M_0(x_0, y_0) \in (C_m) : y = f(x, m)$.
- *Bước 2:* Chứng minh $f'(x_0, m) = k = \text{const}$.
- *Bước 3:* Kết luận $(C_m)$ luôn tiếp xúc với đường thẳng $y = k(x - x_0) + y_0$.

### 3. Phương pháp tách bộ phận nghiệm kép
- *Bước 1:* Biến đổi
$$f(x, m) = \frac{[\alpha(m)x + \beta(m)]^k}{\lambda(x, m)} + \gamma(x),$$
trong đó $2 \le k \in \mathbb{N}$ và $\gamma(x)$ không chứa $m$.
- *Bước 2:* Xét phương trình tương giao $f(x, m) = \gamma(x) \Leftrightarrow [\alpha(m)x + \beta(m)]^k = 0$ có nghiệm kép $x_0 = \dfrac{-\beta(m)}{\alpha(m)}$.
- *Bước 3:* Kết luận $(C_m)$ luôn tiếp xúc với đường cố định $(D)$ có phương trình $y = \gamma(x)$ tại tiếp điểm $M_0(x_0, \gamma(x_0))$.

### 4. Phương pháp tìm tập hợp điểm mà họ đường cong không đi qua
- *Bước 1:* Tìm tập hợp điểm mà họ đường cong không đi qua, chẳng hạn tọa độ của các điểm này thỏa mãn bất phương trình $\alpha(x, y) < \beta(x, y)$.
- *Bước 2:* Dự đoán đường cong cố định là $\alpha(x, y) = \beta(x, y)$.
- *Bước 3:* Chứng minh $(C_m) : y = f(x, m)$ luôn tiếp xúc với $(D) : \alpha(x, y) = \beta(x, y)$.

---

## Bình luận

1. **Phương pháp 1** (thường sử dụng trong Bộ đề Toán) là phương pháp tư duy theo lối kinh điển, tức là: *"Nói đến sự tiếp xúc là phải nghĩ ngay đến yếu tố nghiệm kép"*. Đây là phương pháp giải cơ bản bao quát với dạng bài toán *"Cho biết trước dạng của đường cố định $(D)$"*. Tuy nhiên cách giải này dài, tính toán phức tạp, dễ nhầm lẫn và đặc biệt nó không thích hợp với các bài toán chưa cho biết dạng của đường cố định $(D)$.
2. **Phương pháp 2** chỉ sử dụng được khi họ $(C_m)$ chứa đựng yếu tố luôn tiếp xúc với 1 đường thẳng cố định tại 1 điểm cố định. Nếu sử dụng được thì việc tính toán sẽ đơn giản hơn so với phương pháp 1.
3. **Phương pháp 3** cho cách giải rất ngắn gọn và độc đáo. Điểm khác biệt cơ bản so với 2 phương pháp trên là phương pháp 3 giải quyết được lớp các bài toán chưa cho biết dạng của đường cố định $(D)$.

Muốn sử dụng tốt phương pháp này ta cần chú ý các đặc điểm sau: khéo léo biến đổi
$$f(x, m) = \frac{[\alpha(m)x + \beta(m)]^k}{\lambda(x, m)} + \gamma(x)$$
với $2 \le k \in \mathbb{N}$ và $\gamma(x)$ không chứa $m$. Ta cần phải dự đoán được $\gamma(x)$ theo 1 trong 2 cách:

- **3.1.** Dự đoán $\gamma(x)$ bằng trực quan toán học.
- **3.2.** Đặt $g(x, m) = \dfrac{[\alpha(m)x + \beta(m)]^k}{\lambda(x, m)}$. Khi đó:
$$\frac{\partial f}{\partial m} = \frac{\partial g}{\partial m} = \frac{[\alpha(m)x + \beta(m)]^{k-1}}{\varphi(x, m)} = 0 \Rightarrow x_0 = \frac{-\beta(m)}{\alpha(m)}.$$
Xét 2 khả năng:
  - *(a)* Nếu $x_0 = \dfrac{-\beta(m)}{\alpha(m)}$ là biểu thức có chứa $m$, khi đó ta xác định $\gamma(x)$ bằng cách:
    - *Bước 1:* Giải phương trình $\dfrac{\partial f}{\partial m} = 0 \Rightarrow m = p(x)$.
    - *Bước 2:* Vì nghiệm của $\dfrac{\partial f}{\partial m} = 0$ cũng là nghiệm của $g(x, m) = 0$ nên thế $m = p(x)$ vào hàm số $y = f(x, m)$ ta nhận được ngay $y = \gamma(x)$.
  - *(b)* Nếu $x_0 = \dfrac{-\beta(m)}{\alpha(m)} = a = \text{const}$. Thế $x_0 = a$ vào hàm số $y = f(x, m)$ nhận được $y = b = \text{const}$. Như vậy ta không xác định được ngay $y = \gamma(x)$ mà chỉ biết 1 điểm $(a, b) \in y = \gamma(x)$ cần tìm. Việc khôi phục $\gamma(x)$ phải sử dụng các biện pháp gián tiếp khác nhau tùy theo tình huống cụ thể của các bài toán.

4. **Về mặt hình học** ta có nhận xét sau:
- **4.1.** Nếu $x_0 = \dfrac{-\beta(m)}{\alpha(m)}$ không phụ thuộc vào $m$ thì $(C_m)$ luôn tiếp xúc với $(D)$ tại 1 điểm cố định.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-06-ho-duong-cong-41.svg' | relative_url }}" alt="Minh họa nhận xét 4.1">
  <figcaption>Họ đường cong (C_m) tiếp xúc với (D) tại một điểm cố định</figcaption>
</figure>

- **4.2.** Nếu $x_0 = \dfrac{-\beta(m)}{\alpha(m)}$ phụ thuộc vào $m$ thì $(C_m)$ luôn tiếp xúc với $(D)$ tại các điểm di động trên $(D)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-07-ho-duong-cong-42.svg' | relative_url }}" alt="Minh họa nhận xét 4.2">
  <figcaption>Họ đường cong (C_m) tiếp xúc với (D) tại các điểm di động</figcaption>
</figure>

- **4.3.** Phương pháp 4 thường được sử dụng khi $(C_m)$ là họ đường thẳng còn $(D)$ là một đường cong có "tính chất của hình lồi", ví dụ $(D)$ là đường tròn, Elip, Parabol, ... Nói chính xác hơn, đường cong $(D)$ chia mặt phẳng tọa độ thành 2 miền trái dấu theo phương trình của $(D)$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/228/figures/fig-08-ho-duong-cong-43.svg' | relative_url }}" alt="Minh họa nhận xét 4.3">
  <figcaption>Họ đường thẳng (C_m) bao đường cong lồi (D)</figcaption>
</figure>

---

## Các ví dụ minh họa

### Bài 1
*Chứng minh rằng đồ thị hàm số $y = \dfrac{2x^2 + (1 - m)x + 1 + m}{x - m}$ luôn tiếp xúc với 1 đường thẳng cố định tại 1 điểm cố định.*

**Phương pháp 1.** Họ đồ thị hàm số đã cho luôn tiếp xúc với đường thẳng $y = ax + b$
$$\begin{aligned}
&\Leftrightarrow \text{phương trình } \frac{2x^2 + (1 - m)x + 1 + m}{x - m} = ax + b \text{ có nghiệm kép } \forall m \\
&\Leftrightarrow (a - 2)x^2 + [(1 - a)m + (b - 1)]x - (b + 1)m - 1 = 0 \text{ có nghiệm kép } \forall m \\
&\Leftrightarrow a \ne 2 \text{ và } \Delta = (1 - a)^2 m^2 + [2(1 - a)(b - 1) + 4(a - 2)(b + 1)]m + (b - 1)^2 + 4(a - 2) = 0 \quad \forall m \\
&\Leftrightarrow \begin{cases}
(1 - a)^2 = 0 \\
2(1 - a)(b - 1) + 4(a - 2)(b + 1) = 0 \\
(b - 1)^2 + 4(a - 2) = 0
\end{cases} \Leftrightarrow \begin{cases} a = 1 \\ b = -1. \end{cases}
\end{aligned}$$

Vậy đồ thị hàm số luôn tiếp xúc với đường thẳng $y = x - 1$ tại điểm có hoành độ $x_0 = \dfrac{-B}{2A} = -1 \Rightarrow y_0 = x_0 - 1 = -2$. Tọa độ tiếp điểm là $(-1, -2)$.

**Phương pháp 2.** Điểm cố định $M_0(x_0, y_0)$ thuộc đồ thị:
$$\begin{aligned}
y_0 = \frac{2x_0^2 + (1 - m)x_0 + 1 + m}{x_0 - m} \quad \forall m &\Leftrightarrow (x_0 - y_0 - 1)m + x_0 y_0 - 2x_0^2 - x_0 - 1 = 0 \quad \forall m \\
&\Leftrightarrow \begin{cases} x_0 - y_0 - 1 = 0 \\ x_0 y_0 - 2x_0^2 - x_0 - 1 = 0 \end{cases} \Leftrightarrow \begin{cases} y_0 = x_0 - 1 \\ -(x_0 + 1)^2 = 0 \end{cases} \Leftrightarrow \begin{cases} x_0 = -1 \\ y_0 = -2. \end{cases}
\end{aligned}$$

Mặt khác:
$$y'(x_0) = \frac{2x_0^2 - 4mx_0 + m^2 - 2m - 1}{(x_0 - m)^2} = \frac{(m + 1)^2}{(-1 - m)^2} = 1.$$

Vậy đồ thị hàm số luôn tiếp xúc với đường thẳng cố định là tiếp tuyến với đồ thị tại tiếp điểm $(-1, -2)$, có phương trình $y = y'(x_0)(x - x_0) + y_0 \Leftrightarrow y = x - 1$.

**Phương pháp 3.** Ta biến đổi:
$$y = \frac{(x^2 + 2x + 1) + x^2 - (m + 1)x + m}{x - m} = \frac{(x + 1)^2}{x - m} + (x - 1).$$

Vì phương trình $\dfrac{(x + 1)^2}{x - m} + x - 1 = x - 1 \Leftrightarrow \dfrac{(x + 1)^2}{x - m} = 0$ có nghiệm kép $x = -1$ nên đồ thị luôn tiếp xúc với đường thẳng $y = x - 1$ tại điểm cố định $(-1, -2)$.

---

### Bài 2 [Đề 92I.3]
*Chứng minh rằng tiệm cận xiên của hàm số $y = \dfrac{(m + 1)x^2 - 2mx - (m^3 - m^2 - 2)}{x - m}$ luôn tiếp xúc với 1 parabol cố định.*

**Giải.** Biến đổi $y = (m + 1)x + m(m - 1) + \dfrac{2}{x - m}$, suy ra tiệm cận xiên là:
$$y = (m + 1)x + m(m - 1).$$

**Phương pháp 1.** Giả sử tiệm cận xiên luôn tiếp xúc với parabol $y = ax^2 + bx + c$. Khi đó phương trình $ax^2 + bx + c = (m + 1)x + m(m - 1)$ hay $ax^2 + (b - 1 - m)x + c - m(m - 1) = 0$ có nghiệm kép $\forall m$:
$$\begin{aligned}
&\Leftrightarrow a \ne 0 \text{ và } \Delta = (1 + 4a)m^2 + 2(1 - b - 2a)m + (1 - 2b + b^2 - 4ac) = 0 \quad \forall m \\
&\Leftrightarrow \begin{cases}
1 + 4a = 0 \\
1 - b - 2a = 0 \\
1 - 2b + b^2 - 4ac = 0
\end{cases} \Leftrightarrow \begin{cases}
a = -1/4 \\ b = 3/2 \\ c = -1/4.
\end{cases}
\end{aligned}$$
Suy ra parabol phải tìm là $y = -\dfrac{1}{4}x^2 + \dfrac{3}{2}x - \dfrac{1}{4}$.

**Phương pháp 3.**
- *Bước 1 (Dự đoán Parabol — làm nháp):* $\dfrac{\partial y}{\partial m} = 2m + (x - 1) = 0 \Leftrightarrow m = \dfrac{1 - x}{2}$. Thế $m = \dfrac{1 - x}{2}$ vào phương trình tiệm cận xiên ta được:
$$y = \left(\frac{1 - x}{2} + 1\right)x + \frac{1 - x}{2}\left(\frac{1 - x}{2} - 1\right) = \frac{-x^2 + 6x - 1}{4}.$$
- *Bước 2 (Chứng minh điều dự đoán):* Xét phương trình:
$$(m + 1)x + m(m - 1) = \frac{-x^2 + 6x - 1}{4} \Leftrightarrow m^2 + (x - 1)m + \frac{(x - 1)^2}{4} = 0 \Leftrightarrow \left(m + \frac{x - 1}{2}\right)^2 = 0$$
có nghiệm kép. Vậy tiệm cận xiên luôn tiếp xúc với parabol $y = -\dfrac{1}{4}x^2 + \dfrac{3}{2}x - \dfrac{1}{4}$.

**Phương pháp 4.**
- *Bước 1 (Dự đoán):* Điểm $M(x, y)$ không thuộc tiệm cận xiên nào $\Leftrightarrow m^2 + (x - 1)m + (x - y) = 0$ vô nghiệm $m \Leftrightarrow \Delta = (x - 1)^2 - 4(x - y) < 0 \Leftrightarrow y < \dfrac{-x^2 + 6x - 1}{4}$. Dự đoán đường cố định là $y = \dfrac{-x^2 + 6x - 1}{4}$.
- *Bước 2 (Chứng minh điều dự đoán):* Tương tự Bước 2 của Phương pháp 3, phương trình tương giao đưa về $\left(m + \dfrac{x - 1}{2}\right)^2 = 0$ có nghiệm kép, nên parabol cần tìm là $y = -\dfrac{1}{4}x^2 + \dfrac{3}{2}x - \dfrac{1}{4}$.

---

### Bài 3 [Đề 19Va]
*Chứng minh rằng họ đường thẳng $D(\alpha) : x\cos\alpha + y\sin\alpha + 2\cos\alpha + 1 = 0$ luôn tiếp xúc với 1 đường cong cố định.*

**Phương pháp 3.**
- *Bước 1 (Dự đoán):* Giải hệ:
$$\begin{cases}
f(x, y, \alpha) = 0 \\
\dfrac{\partial f}{\partial \alpha} = 0
\end{cases} \Leftrightarrow \begin{cases}
x\cos\alpha + y\sin\alpha + 2\cos\alpha + 1 = 0 \\
-x\sin\alpha + y\cos\alpha - 2\sin\alpha = 0
\end{cases} \Leftrightarrow \begin{cases}
(x + 2)\cos\alpha + y\sin\alpha = -1 \\
y\cos\alpha - (x + 2)\sin\alpha = 0
\end{cases}$$
$$\Leftrightarrow \begin{cases}
\cos\alpha = -\dfrac{x + 2}{(x + 2)^2 + y^2} \\
\sin\alpha = -\dfrac{y}{(x + 2)^2 + y^2}.
\end{cases}$$
Từ $\cos^2\alpha + \sin^2\alpha = 1$ suy ra:
$$\left[\frac{x + 2}{(x + 2)^2 + y^2}\right]^2 + \left[\frac{y}{(x + 2)^2 + y^2}\right]^2 = 1 \Leftrightarrow (x + 2)^2 + y^2 = 1.$$
Dự đoán đường cố định là đường tròn $(x + 2)^2 + y^2 = 1$.
- *Bước 2 (Chứng minh điều dự đoán):* Gọi $I(-2, 0)$ là tâm đường tròn $(x + 2)^2 + y^2 = 1$, ta có:
$$d(I, D(\alpha)) = \frac{|-2\cos\alpha + 0\cdot\sin\alpha + 2\cos\alpha + 1|}{\sqrt{\cos^2\alpha + \sin^2\alpha}} = 1.$$
Vậy họ $D(\alpha)$ luôn tiếp xúc với đường tròn $(x + 2)^2 + y^2 = 1$.

**Phương pháp 4.**
- *Bước 1 (Dự đoán):* Điểm $M(x, y) \notin$ họ $D(\alpha) \Leftrightarrow (x + 2)\cos\alpha + y\sin\alpha = -1$ vô nghiệm $\alpha \Leftrightarrow (x + 2)^2 + y^2 < (-1)^2 = 1$. Dự đoán là đường tròn $(x + 2)^2 + y^2 = 1$.
- *Bước 2:* Chứng minh giống bước 2 ở trên.

---

### Bài 4
*Chứng minh rằng họ đường cong $y = x^5 - 4x^4 + 3x^3 - 5x^2 + mx + \dfrac{3 - m^2}{4}$ luôn tiếp xúc với 1 đường cong cố định.*

**Phương pháp 3.**
- *Bước 1 (Dự đoán):* $\dfrac{\partial y}{\partial m} = x - \dfrac{m}{2} = 0 \Leftrightarrow m = 2x$. Thế $m = 2x$ vào biểu thức hàm số ta được đường cong cố định dự đoán:
$$y = x^5 - 4x^4 + 3x^3 - 4x^2 + \frac{3}{4}.$$
- *Bước 2 (Chứng minh điều dự đoán):* Xét phương trình:
$$x^5 - 4x^4 + 3x^3 - 5x^2 + mx + \frac{3 - m^2}{4} = x^5 - 4x^4 + 3x^3 - 4x^2 + \frac{3}{4}$$
$$\Leftrightarrow x^2 - mx + \frac{m^2}{4} = \left(x - \frac{m}{2}\right)^2 = 0$$
có nghiệm kép. Vậy họ đường cong đã cho luôn tiếp xúc với đường cong $y = x^5 - 4x^4 + 3x^3 - 4x^2 + \dfrac{3}{4}$.

---

## Một số bài tập áp dụng

1. **[Đề 40I.2]** Chứng minh rằng $\forall m \ne 0$ đồ thị hàm số $y = \dfrac{(m + 1)x + m}{x + m}$ luôn tiếp xúc với 1 đường thẳng cố định.
2. **[Đề 102I.2]** Chứng minh rằng đồ thị hàm số $y = x^2 + (2m + 1)x + m^2 - 1$ luôn tiếp xúc với 1 đường thẳng cố định.
3. **[Đề 41IVa]** Chứng minh rằng họ đường thẳng $D(p) : y = (2p + 1)x - p^2$ luôn tiếp xúc với 1 parabol cố định.
4. **[Đề 143I.2]** Chứng minh rằng đồ thị hàm số $y = \dfrac{-m(x + 1) + x + 2}{m(x + 1) - 1}$ ($m \ne 0$) luôn tiếp xúc với 1 đường thẳng cố định.
5. **[Đề 64I]** Cho $y = \dfrac{x^2\cos\alpha + x + \sin^2\alpha\cos\alpha + \sin\alpha}{x + \cos\alpha}$ ($\alpha \ne k\pi, k \in \mathbb{Z}$). Chứng minh rằng tiệm cận xiên luôn tiếp xúc với parabol cố định. Tìm quỹ tích tiếp điểm.
6. **[Đề 57I]** Cho $y = \dfrac{(m - 2)x - (m^2 - 2m + 4)}{x - m}$. Chứng minh rằng đồ thị hàm số luôn tiếp xúc với hai đường thẳng cố định.
7. **[Đề 67I]** Cho $y = \dfrac{(3m + 1)x - m^2 + m}{x + m}$ ($m \ne 0$). Chứng minh rằng đồ thị hàm số luôn tiếp xúc với hai đường thẳng cố định.
8. **[Đề 141Va]** Chứng minh rằng họ đường thẳng $C(\alpha) : (x - 1)\cos\alpha + (y - 1)\sin\alpha - 4 = 0$ luôn tiếp xúc với một đường cong cố định.
9. Chứng minh rằng họ đường thẳng $D(m) : y = mx + \dfrac{a}{m}$ ($m \ne 0$) luôn tiếp xúc với một parabol cố định.
