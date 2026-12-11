---
layout: thtt_article
title: "Giải một số phương trình vô tỉ có dạng đặc biệt"
slug: "01-giai-mot-so-phuong-trinh-vo-ti-co-dang-dac-biet"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Phước (GV THCS Lê Hồng Phong, Thừa Thiên – Huế)"
issue: 360
month: "06"
year: 2007
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/360/01-giai-mot-so-phuong-trinh-vo-ti-co-dang-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/360/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

> *Trong các kì thi học sinh giỏi cấp THCS hoặc tuyển sinh vào các trường THPT ta thường gặp các dạng phương trình vô tỉ. Ngoài một số cách giải đã được trình bày ở sách giáo khoa, chúng tôi xin được tập hợp cách giải một số phương trình vô tỉ có dạng đặc biệt để giới thiệu cùng bạn đọc.*

### 1. Phương trình dạng $\alpha \cdot P(x) + \beta \cdot Q(x) + \gamma \cdot \sqrt{P(x)\cdot Q(x)} = 0$ ($\alpha\beta\gamma \ne 0$)

**a) Cách giải**

- Nếu $P(x) = 0$ thì $Q(x) = 0$. Dẫn đến giải hệ $\begin{cases} P(x) = 0 \\ Q(x) = 0. \end{cases}$
- Trường hợp $P(x) \ne 0$, ta chia hai vế của phương trình cho $P(x)$ được $\alpha + \beta \cdot \dfrac{Q(x)}{P(x)} + \gamma \cdot \sqrt{\dfrac{Q(x)}{P(x)}} = 0$. Đặt $t = \sqrt{\dfrac{Q(x)}{P(x)}}$ ($t \ge 0$). Phương trình trở thành $\beta t^2 + \gamma t + \alpha = 0$. Từ đó tìm $t$, rồi tìm $x$.

**b) Thí dụ 1.** *Giải phương trình*

$$2(x^2 - 3x + 2) = 3\sqrt{x^3 + 8} \qquad (1).$$

*Lời giải.* Biến đổi phương trình (1) về dạng:

$$2(x^2 - 2x + 4) - 2(x + 2) = 3\sqrt{(x + 2)(x^2 - 2x + 4)}.$$

Điều kiện: $x \ge -2$ (vì $x^2 - 2x + 4 = (x - 1)^2 + 3 > 0$). Do $x = -2$ không phải là nghiệm của (1) nên chia hai vế cho $x + 2$ ta được:

$$\frac{2(x^2 - 2x + 4)}{x + 2} - 3\sqrt{\frac{x^2 - 2x + 4}{x + 2}} - 2 = 0.$$

Đặt $t = \sqrt{\dfrac{x^2 - 2x + 4}{x + 2}}$ ($t \ge 0$) ta có $2t^2 - 3t - 2 = 0 \Leftrightarrow t = -\dfrac{1}{2}$ (loại) hoặc $t = 2$.

Với $t = 2$ thì $\sqrt{\dfrac{x^2 - 2x + 4}{x + 2}} = 2 \Leftrightarrow x^2 - 6x - 4 = 0 \Leftrightarrow x = 3 + \sqrt{13}$ hoặc $x = 3 - \sqrt{13}$ (thỏa mãn).

Vậy tập nghiệm của phương trình (1) là $\{3 \pm \sqrt{13}\}$. $\square$

### 2. Phương trình dạng $\alpha\bigl(P(x) + Q(x)\bigr) + \beta\bigl(\sqrt{P(x)} \pm \sqrt{Q(x)}\bigr) \pm 2\alpha\sqrt{P(x)\cdot Q(x)} + \gamma = 0$ ($\alpha^2 + \beta^2 \ne 0$)

**a) Cách giải.** Đặt $t = \sqrt{P(x)} \pm \sqrt{Q(x)}$ thì $t^2 = P(x) + Q(x) \pm 2\sqrt{P(x)\cdot Q(x)}$. Phương trình trên trở thành $\alpha t^2 + \beta t + \gamma = 0$. Giải phương trình tìm $t$ rồi thay $t = \sqrt{P(x)} \pm \sqrt{Q(x)}$ để tìm nghiệm của phương trình.

**b) Thí dụ 2.** *Giải phương trình*

$$\sqrt{2x + 3} + \sqrt{x + 1} = 3x + 2\sqrt{2x^2 + 5x + 3} - 16 \qquad (2).$$

*Lời giải.* Biến đổi phương trình (2) về dạng:

$$\sqrt{2x + 3} + \sqrt{x + 1} = 2x + 3 + x + 1 + 2\sqrt{(2x + 3)(x + 1)} - 20.$$

Đặt $t = \sqrt{2x + 3} + \sqrt{x + 1}$ ($t \ge 0$) thì $t^2 = 3x + 4 + 2\sqrt{2x + 3}\sqrt{x + 1}$. Dẫn đến $t^2 - t - 20 = 0 \Leftrightarrow t = -4$ (loại) hoặc $t = 5$.

Thay $t = 5$ vào $t = \sqrt{2x + 3} + \sqrt{x + 1}$ ta được:

$$\sqrt{2x + 3} + \sqrt{x + 1} = 5 \Leftrightarrow \begin{cases} x \ge -1 \\ 2\sqrt{2x + 3}\sqrt{x + 1} = 21 - 3x \end{cases} \Leftrightarrow \begin{cases} -1 \le x \le 7 \\ x^2 - 146x + 429 = 0 \end{cases} \Leftrightarrow x = 73 - \sqrt{4755}.$$

Vậy phương trình (2) có nghiệm duy nhất $x = 73 - \sqrt{4755}$. $\square$

### 3. Phương trình dạng $ax^2 + bx + c = \sqrt{px^2 + qx + r}$ trong đó $\dfrac{a}{p} = \dfrac{b}{q}$

**a) Cách giải.** Đặt $t = \sqrt{px^2 + qx + r}$ ($t \ge 0$). Phương trình trên trở thành $\alpha t^2 + \beta t + \gamma = 0$. Từ đó tìm $t$, rồi tìm $x$.

**b) Thí dụ 3.** *Giải phương trình*

$$4x^2 + 10x + 9 = 5\sqrt{2x^2 + 5x + 3} \qquad (3).$$

*Lời giải.* Đặt $t = \sqrt{2x^2 + 5x + 3}$ ($t \ge 0$) thì $t^2 = 2x^2 + 5x + 3 \Leftrightarrow 2t^2 + 3 = 4x^2 + 10x + 9$. Phương trình (3) trở thành $2t^2 - 5t + 3 = 0 \Leftrightarrow t = 1$ hoặc $t = \dfrac{3}{2}$.

- Với $t = 1$ thì $\sqrt{2x^2 + 5x + 3} = 1 \Leftrightarrow 2x^2 + 5x + 2 = 0 \Leftrightarrow x = -2$ hoặc $x = -\dfrac{1}{2}$.
- Với $t = \dfrac{3}{2}$ thì $\sqrt{2x^2 + 5x + 3} = \dfrac{3}{2} \Leftrightarrow 8x^2 + 20x + 3 = 0 \Leftrightarrow x = \dfrac{-5 \pm \sqrt{19}}{4}$.

Vậy tập nghiệm của phương trình (3) là $\left\{-2, -\dfrac{1}{2}, \dfrac{-5 \pm \sqrt{19}}{4}\right\}$. $\square$

### 4. Phương trình dạng $\sqrt{F(x) + a} \pm \sqrt{F(x)} = b$

**a) Cách giải.** Nhân hai vế của phương trình với biểu thức liên hợp $\sqrt{F(x) + a} \mp \sqrt{F(x)} \ne 0$. Lúc đó ta có hệ phương trình:

$$\begin{cases} \sqrt{F(x) + a} \pm \sqrt{F(x)} = b \\ \sqrt{F(x) + a} \mp \sqrt{F(x)} = \dfrac{a}{b}. \end{cases}$$

Giải hệ trên ta tìm được $x$.

**b) Thí dụ 4.** *Giải phương trình*

$$\sqrt{4x^2 + 5x + 1} + \sqrt{4x^2 + 5x + 7} = 3 \qquad (4).$$

*Lời giải.* Ta có $4x^2 + 5x + 7 = \left(2x + \dfrac{5}{4}\right)^2 + \dfrac{87}{16} > 0$ với mọi $x$; và $4x^2 + 5x + 1 = \left(2x + \dfrac{5}{4}\right)^2 - \dfrac{9}{16} \ge 0 \Leftrightarrow x \ge -\dfrac{1}{2}$ hoặc $x \le -1$.

Nhân hai vế với $\sqrt{4x^2 + 5x + 7} - \sqrt{4x^2 + 5x + 1} \ne 0$, phương trình (4) trở thành:

$$\sqrt{4x^2 + 5x + 7} - \sqrt{4x^2 + 5x + 1} = 2 \qquad (5).$$

Cộng theo vế của (4) và (5) và biến đổi dẫn đến $16x^2 + 20x + 3 = 0 \Leftrightarrow x = \dfrac{-5 \pm \sqrt{13}}{8}$ (thỏa mãn ĐK). *(Ghi chú: trong bản in gốc in nhầm $x = -10 \pm 2\sqrt{13}$).* $\square$

### Bài tập tự luyện

Mời các bạn tham gia giải các phương trình sau:

1. $\sqrt{x^4 + x^2 + 1} = x^2 - 3x + 1$;
2. $\sqrt{4x + 3} + \sqrt{2x + 1} = 6x + \sqrt{8x^2 + 10x + 3} - 16$;
3. $18x^2 - 18x + 5 = 3\sqrt[3]{9x^2 - 9x + 2}$;
4. $\sqrt{3x^2 + 5x + 1} - \sqrt{3x^2 + 5x - 7} = 2$;
5. $\sqrt{3x + 8 + 6\sqrt{3x - 1}} + \sqrt{3x + 8 - 6\sqrt{3x - 1}} = 3x + 4$.
