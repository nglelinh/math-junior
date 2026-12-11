---
layout: thtt_article
title: "Ôn tập kiến thức thông qua việc giải một bài toán"
slug: "08-on-tap-kien-thuc-thong-qua-viec-giai-mot-bai-toan"
section: "Diễn đàn dạy học toán"
author: "Nguyễn Văn Nhiệm (GV THPT chuyên Lam Sơn, Thanh Hóa)"
issue: 370
month: "04"
year: 2008
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/370/08-on-tap-kien-thuc-thong-qua-viec-giai-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

*Việc ôn tập cho học sinh cuối bậc THPT thông qua cách tiếp cận lời giải của một bài toán bằng những tuyến kiến thức khác nhau sẽ giúp cho việc củng cố và nắm vững kiến thức một cách vững chắc. Sau đây là bài toán có nội dung như vậy.*

**BÀI TOÁN.** *Cho $a > c, b > c > 0$. Chứng minh rằng:*

$$\sqrt{c(a - c)} + \sqrt{c(b - c)} \le \sqrt{ab} \qquad (*)$$

### Cách 1. Dùng các phép biến đổi tương đương

$$(*) \Leftrightarrow c(a - c) + c(b - c) + 2\sqrt{c(a - c)}\sqrt{c(b - c)} \le ab \Leftrightarrow \left(c - \sqrt{(a - c)(b - c)}\right)^2 \ge 0.$$

Vậy BĐT $(*)$ luôn đúng.

### Cách 2. Sử dụng các bất đẳng thức cơ bản

**Lời giải 1** *(Sử dụng bất đẳng thức giữa trung bình cộng và trung bình nhân).* Ta có:

$$\sqrt{\frac{c}{b} \cdot \frac{a - c}{a}} \le \frac{1}{2}\left(\frac{c}{b} + \frac{a - c}{a}\right) \quad \text{và} \quad \sqrt{\frac{c}{a} \cdot \frac{b - c}{b}} \le \frac{1}{2}\left(\frac{c}{a} + \frac{b - c}{b}\right).$$

Cộng theo từng vế hai BĐT trên được BĐT $(*)$.

**Lời giải 2** *(Sử dụng bất đẳng thức Bunyakovski).*

$$\left(\sqrt{c(a - c)} + \sqrt{c(b - c)}\right)^2 \le (c + (b - c))(c + (a - c)) = ab \Rightarrow \sqrt{c(a - c)} + \sqrt{c(b - c)} \le \sqrt{ab}. \quad \square$$

### Cách 3. Sử dụng phương pháp vectơ và tọa độ

Biểu thức ở vế trái của $(*)$ có thể xem là tích vô hướng của hai vectơ, vì vậy có thể dùng phương pháp vectơ và tọa độ để giải bài toán này.

**Lời giải 1** *(Sử dụng vectơ và tọa độ trong mặt phẳng).* Trong mặt phẳng tọa độ $Oxy$, xét $\vec{u} = (\sqrt{c}; \sqrt{b - c})$, $\vec{v} = (\sqrt{a - c}; \sqrt{c})$. Ta có $\vec{u} \cdot \vec{v} = \sqrt{c(a - c)} + \sqrt{c(b - c)}$; $|\vec{u}| \cdot |\vec{v}| = \sqrt{ab}$, mà $\vec{u} \cdot \vec{v} \le |\vec{u}| \cdot |\vec{v}|$ nên dẫn đến BĐT $(*)$.

**Lời giải 2** *(Dùng tọa độ trong không gian).* Trong không gian $Oxyz$, xét $A(\sqrt{c}; \sqrt{a - c}; 0)$, $B(-\sqrt{c}; \sqrt{b - c}; 0)$ và $O(0; 0; 0)$. Ta có:

$$\frac{1}{2}\left|\left[\overrightarrow{OA}; \overrightarrow{OB}\right]\right| = S_{OAB} \Rightarrow \frac{1}{2}\left(\sqrt{c(a - c)} + \sqrt{c(b - c)}\right) = \frac{1}{2}\sqrt{ab}\sin\widehat{AOB}.$$

Do đó $\sqrt{c(a - c)} + \sqrt{c(b - c)} \le \sqrt{ab}$ (vì $\sin\widehat{AOB} \le 1$). $\square$

### Cách 4. Sử dụng phương pháp hình học

**Lời giải 1** *(h. 1).* Ta có thể xem $\sqrt{c}, \sqrt{a - c}, \sqrt{b - c}$ là độ dài những đoạn thẳng, do đó dựng hai tam giác vuông $CHA$ và $CHB$ có chung cạnh góc vuông $CH = \sqrt{c}$ và $HA = \sqrt{a - c}$, $HB = \sqrt{b - c}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/figures/on-tap-h1.svg' | relative_url }}" alt="Hình 1 — Cách giải hình học 1">
  <figcaption>Hình 1</figcaption>
</figure>

Ta có $S_{CHA} + S_{CHB} = S_{CAB} \Rightarrow \dfrac{1}{2}CH \cdot HA + \dfrac{1}{2}CH \cdot HB = \dfrac{1}{2}CA \cdot CB \cdot \sin\widehat{ACB}$, hay:

$$\sqrt{c(a - c)} + \sqrt{c(b - c)} = \sqrt{ab} \cdot \sin\widehat{ACB} \le \sqrt{ab}. \quad \square$$

**Lời giải 2.** Có thể xem $\sqrt{ab}, \sqrt{c(a - c)}, \sqrt{c(b - c)}$ là trung bình nhân của những đoạn thẳng *(h. 2)*: $\sqrt{c(a - c)} = HE$, $\sqrt{c(b - c)} = KF$, $\sqrt{ab} = MN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/370/figures/on-tap-h2.svg' | relative_url }}" alt="Hình 2 — Cách giải hình học 2">
  <figcaption>Hình 2</figcaption>
</figure>

Ta có $\sqrt{c(a - c)} + \sqrt{c(b - c)} = HE + KF = 2MI$. Dễ thấy kết quả $2MI \le MN$ (với chú ý $PQ$ là tiếp tuyến chung của hai đường tròn $(O)$ và $(O')$). Vậy $\sqrt{c(a - c)} + \sqrt{c(b - c)} \le \sqrt{ab}$. $\square$

### Cách 5. Sử dụng điều kiện có nghiệm của phương trình bậc hai

Đặt $y = \sqrt{c(a - c)} + \sqrt{c(b - c)}$. Ta xem $c$ là biến số. Nếu $y_0$ là một giá trị của hàm số ứng với một giá trị nào đó của $c$ ($c \in (0; \min(a, b))$) thì $y_0 > 0$ và ta có $y_0 = \sqrt{c(a - c)} + \sqrt{c(b - c)}$. Từ đó:

$$y_0 - \sqrt{c(a - c)} = \sqrt{c(b - c)} \Rightarrow y_0^2 + c(a - b) = 2y_0\sqrt{c(a - c)}$$

$$\Rightarrow \left((a - b)^2 + 4y_0^2\right)c^2 - 2y_0^2(a + b)c + y_0^4 = 0 \qquad (**)$$

Do phương trình $(**)$ có nghiệm nên $\Delta'_c \ge 0$:

$$y_0^4(a + b)^2 - y_0^4\left((a - b)^2 + 4y_0^2\right) \ge 0 \Rightarrow 4y_0^4(ab - y_0^2) \ge 0 \Rightarrow y_0^2 \le ab \Rightarrow y_0 \le \sqrt{ab}. \quad \square$$

### Cách 6. Dùng đạo hàm khảo sát hàm số

**Lời giải 1** *(Xem $c$ là biến số).* Xét hàm số $f(c) = \sqrt{c(a - c)} + \sqrt{c(b - c)}$, với $c \in (0; \min(a, b))$. Ta có:

$$f'(c) = \frac{(\sqrt{a - c} + \sqrt{b - c})(\sqrt{(a - c)(b - c)} - c)}{2\sqrt{c(a - c)(b - c)}} = 0 \Leftrightarrow c = \frac{ab}{a + b}.$$

$f'(c) < 0 \Leftrightarrow c > \dfrac{ab}{a + b}$. $f'(c)$ đổi dấu từ dương sang âm khi $c$ đi qua điểm $c_0 = \dfrac{ab}{a + b}$ từ trái sang phải, nên hàm số chỉ có một giá trị cực đại tại $c = \dfrac{ab}{a + b}$. Do đó hàm số $f(c)$ đạt giá trị lớn nhất:

$$\max_{(0; \min(a, b))} f(c) = f\left(\frac{ab}{a + b}\right) = \sqrt{ab}. \quad \square$$

**Lời giải 2** *(Xem $a$ hoặc $b$ là biến số).* Xét hàm số $f(x) = \sqrt{c(x - c)} - \sqrt{xb} + \sqrt{c(b - c)}$, với $x \in (c; +\infty)$ và $b > c$.

$$f'(x) = \frac{\sqrt{cb}(\sqrt{xc} - \sqrt{b(x - c)})}{2\sqrt{bcx(x - c)}} = 0 \Leftrightarrow x = \frac{bc}{b - c};$$

$f'(x) > 0 \Leftrightarrow x < \dfrac{bc}{b - c}$ suy ra hàm $f(x)$ đồng biến trên $\left(c; \dfrac{bc}{b - c}\right)$ và nghịch biến trên $\left(\dfrac{bc}{b - c}; +\infty\right)$. Lại có $f\left(\dfrac{bc}{b - c}\right) = 0$ suy ra:

$$f(a) = \sqrt{c(a - c)} - \sqrt{ab} + \sqrt{c(b - c)} \le 0, \; \forall a > c \Rightarrow \sqrt{c(a - c)} + \sqrt{c(b - c)} \le \sqrt{ab}. \quad \square$$

### Cách 7. Sử dụng phép thế lượng giác

**Lời giải 1.** Vì $0 < \dfrac{c}{a} < 1$ và $0 < \dfrac{c}{b} < 1$ nên tồn tại các số $\alpha, \beta \in \left(0; \dfrac{\pi}{2}\right)$ sao cho $\cos^2\alpha = \dfrac{c}{a}$ và $\cos^2\beta = \dfrac{c}{b}$. Khi đó:

$$\sqrt{c(a - c)} + \sqrt{c(b - c)} = \sqrt{(a - a\cos^2\alpha)b\cos^2\beta} + \sqrt{(b - b\cos^2\beta)a\cos^2\alpha} = \sqrt{ab}\sin(\alpha + \beta) \le \sqrt{ab}. \quad \square$$

**Lời giải 2.** Ta có:

$$\sqrt{c(a - c)} + \sqrt{c(b - c)} = \sqrt{\frac{a^2}{4} - \left(c - \frac{a}{2}\right)^2} + \sqrt{\frac{b^2}{4} - \left(c - \frac{b}{2}\right)^2} = y.$$

Đặt $c - \dfrac{a}{2} = \dfrac{a}{2}\cos\alpha$ và $c - \dfrac{b}{2} = \dfrac{b}{2}\cos\beta$, với $\alpha, \beta \in (0; \pi)$. Ta được $y = \dfrac{a}{2}\sin\alpha + \dfrac{b}{2}\sin\beta$ và $\dfrac{a}{2} - \dfrac{b}{2} = \dfrac{b}{2}\cos\beta - \dfrac{a}{2}\cos\alpha$. Suy ra:

$$y^2 + \left(\frac{a}{2} - \frac{b}{2}\right)^2 = \left(\frac{a}{2}\sin\alpha + \frac{b}{2}\sin\beta\right)^2 + \left(\frac{b}{2}\cos\beta - \frac{a}{2}\cos\alpha\right)^2 = \frac{a^2}{4} + \frac{b^2}{4} - \frac{ab}{2}\cos(\alpha + \beta),$$

suy ra $y^2 = \dfrac{ab}{2}(1 - \cos(\alpha + \beta))$. Do đó $y^2 = ab\sin^2\left(\dfrac{\alpha + \beta}{2}\right) \le ab \Rightarrow y \le \sqrt{ab}$. $\square$

### Lời bình và bài tập luyện tập

Với việc giải bài toán trên, học sinh đã được ôn luyện kiến thức về phương trình, bất phương trình, khảo sát hàm số, phương pháp vectơ và toạ độ trong mặt phẳng và trong không gian, hệ thức lượng trong tam giác vuông, các công thức biến đổi lượng giác,... Mời các bạn cùng ôn tập kiến thức thông qua việc giải hai bài toán sau đây bằng nhiều cách khác nhau nhé.

- **Bài 1.** Cho $a, b, c$ là ba cạnh của một tam giác vuông, $c$ là cạnh huyền; $x, y$ là hai số thực thoả mãn hệ thức $ax + by = c$. Chứng minh rằng $x^2 + y^2 \ge 1$.
- **Bài 2.** Cho ba số dương $a, b, c$. Chứng minh rằng $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} \ge \dfrac{3}{2}$.
