---
layout: thtt_article
title: "Cách tính tích phân một số hàm số vô tỉ"
slug: "05-cach-tinh-tich-phan-mot-so-ham-so-vo-ti"
section: "Chuẩn bị thi vào đại học"
author: "Lê Hồ Quý (GV THPT Duy Tân, Kon Tum)"
issue: 403
month: "01"
year: 2011
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/403/05-cach-tinh-tich-phan-mot-so-ham-so-vo-ti/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/photos/header-dai-hoc.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

Trong bài viết này, chúng tôi xin giới thiệu cách tính một số dạng cơ bản của tích phân hàm số vô tỉ thường gặp trong các kì thi tốt nghiệp Trung học phổ thông và tuyển sinh vào các trường Đại học, Cao đẳng.

### 1. Tính tích phân dạng

$$\int R\left(x, \left(\frac{ax + b}{cx + d}\right)^{\frac{m}{n}}, \ldots, \left(\frac{ax + b}{cx + d}\right)^{\frac{r}{s}}\right)\mathrm{d}x,$$

trong đó $m, n, \ldots, r, s$ là các số nguyên dương và $a, b, c, d$ là các hằng số.

**Cách giải.** Đặt $\dfrac{ax + b}{cx + d} = t^k$, với $k$ là bội chung nhỏ nhất (BCNN) của các mẫu số $\{n, \ldots, s\}$.

**Thí dụ 1.** *Tính tích phân $I = \displaystyle\int_{1}^{2} \frac{x}{1 + \sqrt{x - 1}}\,\mathrm{d}x$.*

**Lời giải.** Đặt $t = \sqrt{x - 1}$ thì $x = t^2 + 1 \Rightarrow \mathrm{d}x = 2t\,\mathrm{d}t$. Khi $x = 1 \Rightarrow t = 0$; $x = 2 \Rightarrow t = 1$. Từ đó

$$I = \int_{0}^{1} \frac{t^2 + 1}{1 + t} \cdot 2t\,\mathrm{d}t = 2\int_{0}^{1} \frac{t^3 + t}{1 + t}\,\mathrm{d}t = 2\int_{0}^{1} \left(t^2 - t + 2 - \frac{2}{t + 1}\right)\mathrm{d}t = \frac{11}{3} - 4\ln 2. \quad \blacksquare$$

**Thí dụ 2.** *Tính tích phân $I = \displaystyle\int_{-1}^{0} \frac{1 - \sqrt{x + 1}}{1 + \sqrt[3]{x + 1}}\,\mathrm{d}x$.*

**Lời giải.** Để ý rằng $\operatorname{BCNN}(2, 3) = 6$. Đặt $t^6 = x + 1$ thì $\mathrm{d}x = 6t^5\,\mathrm{d}t$. Khi $x = -1 \Rightarrow t = 0$; $x = 0 \Rightarrow t = 1$. Vậy

$$I = 6\int_{0}^{1} \frac{t^5 - t^8}{1 + t^2}\,\mathrm{d}t = 6\int_{0}^{1} \left(-t^6 + t^4 + t^3 - t^2 - t + 1 + \frac{t - 1}{t^2 + 1}\right)\mathrm{d}t$$

$$= 6\left(-\frac{t^7}{7} + \frac{t^5}{5} + \frac{t^4}{4} - \frac{t^3}{3} - \frac{t^2}{2} + t\right)\Bigg|_{0}^{1} + 3\int_{0}^{1} \frac{\mathrm{d}(t^2 + 1)}{t^2 + 1} - 6\int_{0}^{1} \frac{\mathrm{d}t}{t^2 + 1}$$

$$= \frac{199}{70} + 3\ln(t^2 + 1)\Big|_{0}^{1} - 6\int_{0}^{1} \frac{\mathrm{d}t}{t^2 + 1} = \frac{199}{70} + 3\ln 2 - \frac{3\pi}{2}. \quad \blacksquare$$

---

### 2. Tính tích phân dạng

$$\int R\left(x, \sqrt{ax^2 + bx + c}\right)\mathrm{d}x,$$

trong đó $a, b, c$ là các hằng số, $a \ne 0$.

**Cách giải chung.** Có thể tìm lời giải theo một trong hai hướng sau:

- **Hướng thứ nhất (Lượng giác hóa).** Xét tam thức bậc hai dưới dấu căn:

  $$ax^2 + bx + c = a\left[\left(x + \frac{b}{2a}\right)^2 - \frac{b^2 - 4ac}{4a^2}\right].$$

  Đặt $t = x + \dfrac{b}{2a}$ thì $\mathrm{d}t = \mathrm{d}x$. Tùy theo dấu của biệt thức $\Delta$ và $a$ mà ta có thể đưa tích phân trên về một trong ba tích phân sau:

  $$\int R_1\left(t, \sqrt{\alpha^2 + t^2}\right)\mathrm{d}t; \qquad \int R_2\left(t, \sqrt{\alpha^2 - t^2}\right)\mathrm{d}t; \qquad \int R_3\left(t, \sqrt{t^2 - \alpha^2}\right)\mathrm{d}t.$$

  Để tính các tích phân này, ta thường đặt các biến phụ tương ứng $t = \alpha \tan u$, $t = \alpha \sin u$, $t = \dfrac{\alpha}{\cos u}$.

- **Hướng thứ hai (Hữu tỉ hóa).** Sử dụng các *Phép biến đổi Euler*. Cụ thể là:
  - Với $a > 0$ thì đặt $\sqrt{ax^2 + bx + c} = t \pm \sqrt{a}x$.
  - Với $c > 0$ thì đặt $\sqrt{ax^2 + bx + c} = tx \pm \sqrt{c}$.
  - Nếu $ax^2 + bx + c$ có nghiệm $x_1$ và $x_2$ thì đặt $\sqrt{ax^2 + bx + c} = t(x - x_1)$ hoặc $\sqrt{ax^2 + bx + c} = t(x - x_2)$.

**Thí dụ 3.** *Tính tích phân $I = \displaystyle\int_{-1}^{1} \frac{\mathrm{d}x}{\sqrt{x^2 - 2x + 5}}$.*

**Lời giải.** Đặt $t = x - 1 + \sqrt{(x - 1)^2 + 4}$ thì

$$\mathrm{d}t = \left(1 + \frac{x - 1}{\sqrt{(x - 1)^2 + 4}}\right)\mathrm{d}x = \frac{t\,\mathrm{d}x}{\sqrt{(x - 1)^2 + 4}} \Rightarrow \frac{\mathrm{d}x}{\sqrt{(x - 1)^2 + 4}} = \frac{\mathrm{d}t}{t}.$$

Khi $x = -1 \Rightarrow t = 2(\sqrt{2} - 1)$; $x = 1 \Rightarrow t = 2$. Từ đó

$$I = \int_{2(\sqrt{2} - 1)}^{2} \frac{\mathrm{d}t}{t} = \ln(\sqrt{2} + 1). \quad \blacksquare$$

*Lưu ý.* 1) Ta cũng có thể đặt $x - 1 = 2\tan t$.

2) Để tính tích phân dạng $\displaystyle\int \frac{\mathrm{d}x}{\sqrt{ax^2 + bx + c}}$, ta thường tách bình phương đủ trong tam thức bậc hai rồi đưa về tính các tích phân cơ bản dạng

$$\int \frac{\mathrm{d}x}{\sqrt{a^2 - x^2}} = \arcsin\frac{x}{a} + C \quad \text{hoặc dạng} \quad \int \frac{\mathrm{d}x}{\sqrt{x^2 + \lambda}} = \ln\left|x + \sqrt{x^2 + \lambda}\right| + C.$$

**Thí dụ 4.** *Tính tích phân $I = \displaystyle\int_{0}^{1} \frac{(x + 4)\mathrm{d}x}{\sqrt{x^2 + 4x + 5}}$.*

**Lời giải.** Ta có

$$I = \int_{0}^{1} \frac{(x + 2)\mathrm{d}x}{\sqrt{x^2 + 4x + 5}} + 2\int_{0}^{1} \frac{\mathrm{d}x}{\sqrt{x^2 + 4x + 5}} = \frac{1}{2}\int_{0}^{1} \frac{\mathrm{d}(x^2 + 4x + 5)}{\sqrt{x^2 + 4x + 5}} + 2\int_{0}^{1} \frac{\mathrm{d}x}{\sqrt{(x + 2)^2 + 1}}$$

$$= \sqrt{10} - \sqrt{5} + 2\ln\frac{3 + \sqrt{10}}{2 + \sqrt{5}}. \quad \blacksquare$$

*Lưu ý.* Để tính tích phân $I = \displaystyle\int \frac{(mx + n)\mathrm{d}x}{\sqrt{ax^2 + bx + c}}$, ta biến đổi tích phân đó về dạng

$$I = \frac{m}{2a}\int \frac{(2ax + b)\mathrm{d}x}{\sqrt{ax^2 + bx + c}} + \left(n - \frac{mb}{2a}\right)\int \frac{\mathrm{d}x}{\sqrt{ax^2 + bx + c}}.$$

**Thí dụ 5.** *Tính tích phân $I = \displaystyle\int_{-\frac{1}{2}}^{\frac{1}{2}} \frac{\mathrm{d}x}{(2x + 3)\sqrt{4x^2 + 12x + 5}}$.*

**Lời giải.** Ta có $I = \dfrac{1}{2}\displaystyle\int_{-\frac{1}{2}}^{\frac{1}{2}} \frac{\mathrm{d}(2x + 3)}{(2x + 3)\sqrt{(2x + 3)^2 - 4}}$.

Đặt $2x + 3 = \dfrac{1}{t}$ thì $\mathrm{d}(2x + 3) = -\dfrac{\mathrm{d}t}{t^2}$. Khi $x = -\dfrac{1}{2} \Rightarrow t = \dfrac{1}{2}$; $x = \dfrac{1}{2} \Rightarrow t = \dfrac{1}{4}$. Lúc đó

$$I = -\frac{1}{2}\int_{\frac{1}{2}}^{\frac{1}{4}} \frac{\mathrm{d}t}{t\sqrt{\frac{1}{t^2} - 4}} = \frac{1}{2}\int_{\frac{1}{4}}^{\frac{1}{2}} \frac{\mathrm{d}t}{\sqrt{1 - 4t^2}}.$$

Đặt $t = \dfrac{1}{2}\sin u$, $u \in \left[\dfrac{\pi}{6}; \dfrac{\pi}{2}\right]$ thì $\mathrm{d}t = \dfrac{1}{2}\cos u\,\mathrm{d}u$. Khi $t = \dfrac{1}{4} \Rightarrow u = \dfrac{\pi}{6}$; $t = \dfrac{1}{2} \Rightarrow u = \dfrac{\pi}{2}$. Từ đó

$$I = \frac{1}{4}\int_{\frac{\pi}{6}}^{\frac{\pi}{2}} \frac{\cos u\,\mathrm{d}u}{\cos u} = \frac{1}{4}\int_{\frac{\pi}{6}}^{\frac{\pi}{2}} \mathrm{d}u = \frac{\pi}{12}. \quad \blacksquare$$

*Lưu ý.* Với tích phân dạng $\displaystyle\int \frac{\mathrm{d}x}{(mx + n)\sqrt{ax^2 + bx + c}}$ ($a(m^2 + n^2) \ne 0$), ngoài cách giải chung bằng phép thế lượng giác, ta còn có thể giải bằng phép thế đại số: đặt $t = \sqrt{ax^2 + bx + c}$; hoặc $\dfrac{1}{t} = \sqrt{ax^2 + bx + c}$; hoặc $t = mx + n$; hoặc $\dfrac{1}{t} = mx + n$.

**Thí dụ 6.** *Tính tích phân $I = \displaystyle\int_{0}^{1} \sqrt{1 + 6x - 3x^2}\,\mathrm{d}x$.*

**Lời giải.** Ta có $I = \displaystyle\int_{0}^{1} \sqrt{4 - 3(x - 1)^2}\,\mathrm{d}x$. Đặt $x - 1 = \dfrac{2}{\sqrt{3}}\sin t$, $t \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]$ thì $\mathrm{d}x = \dfrac{2}{\sqrt{3}}\cos t\,\mathrm{d}t$. Khi $x = 0 \Rightarrow t = -\dfrac{\pi}{3}$; $x = 1 \Rightarrow t = 0$. Ta có

$$I = \frac{4}{\sqrt{3}}\int_{-\frac{\pi}{3}}^{0} \cos^2 t\,\mathrm{d}t = \frac{2}{\sqrt{3}}\int_{-\frac{\pi}{3}}^{0} (1 + \cos 2t)\,\mathrm{d}t = \frac{2\pi}{3\sqrt{3}} + \frac{1}{2}. \quad \blacksquare$$

---

### BÀI TẬP

Tính các tích phân sau:

1. $I = \displaystyle\int_{0}^{2} \frac{x + 1}{\sqrt[3]{3x + 2}}\,\mathrm{d}x$;
2. $I = \displaystyle\int_{0}^{1} \frac{\mathrm{d}x}{\sqrt{x + 3} + \sqrt{x + 1}}$;
3. $I = \displaystyle\int_{0}^{\frac{63}{2}} \frac{\mathrm{d}x}{\sqrt[3]{2x + 1} + \sqrt{2x + 1}}$;
4. $I = \displaystyle\int_{4}^{5} \frac{\mathrm{d}x}{\sqrt{x^2 - 4x + 3}}$;
5. $I = \displaystyle\int_{\sqrt{5}}^{2\sqrt{3}} \frac{\mathrm{d}x}{x\sqrt{x^2 + 4}}$;
6. $I = \displaystyle\int_{-3}^{-2} \frac{(7x - 4)\mathrm{d}x}{\sqrt{x^2 - 2x - 3}}$;
7. $I = \displaystyle\int_{0}^{1} \frac{\mathrm{d}x}{(x + 1)\sqrt{x^2 - 4x + 5}}$;
8. $I = \displaystyle\int_{0}^{1} (x + 7)\sqrt{3 + 2x - x^2}\,\mathrm{d}x$. *(HD: Đặt $x = 1 + 2\cos 2t$).*

---

### Mừng Xuân Tân Mão

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/403/photos/mung-xuan-tan-mao.webp' | relative_url }}" alt="Mừng Xuân Tân Mão 2011">
</figure>

> *Hội tụ thơ vui đón Tết Mèo*
> *Mặn tình yêu toán lắm cheo leo*
> *Đời vui giông tố không chùn bước*
> *Nghiệp trọng chông gai vẫn cứ trèo*
> *Lẽ sống khuôn vàng trò, bạn quý*
> *Gương trong thước ngọc cháu con theo*
> *Không gian hội nhập chân trời mở*
> *Giỏi toán vươn xa chẳng chịu nghèo.*
>
> **ĐÀO TAM** *(GV khoa Toán, ĐH Vinh)*
