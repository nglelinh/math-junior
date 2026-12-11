---
layout: thtt_article
title: "Kĩ thuật tính giới hạn bằng vô cực trong chương trình mới"
slug: "08-ki-thuat-tinh-gioi-han-bang-vo-cuc-trong-chuong-trinh-moi"
section: "Diễn đàn dạy học toán"
author: "Võ Trọng Trí (GV THPT Anh Sơn 1, Nghệ An)"
issue: 394
month: "04"
year: 2010
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/394/08-ki-thuat-tinh-gioi-han-bang-vo-cuc-trong-chuong-trinh-moi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/394/photos/header-dien-dan.webp' | relative_url }}" alt="Diễn đàn dạy học toán">
</figure>

Trong chương trình Toán lớp 11 hiện hành, việc các giới hạn có kết quả bằng vô cực được phân biệt rõ ràng bằng $+\infty$ hoặc $-\infty$ chứ không chung chung như chương trình cũ. Do đó những kĩ thuật cũ sẽ khó xác định giới hạn nào bằng $+\infty$, giới hạn nào bằng $-\infty$. Các thí dụ trong sách giáo khoa cũng chưa đưa ra được một kĩ thuật chung cho các bài toán này.

Thông qua các bài toán cụ thể sau đây, chúng tôi xin mạnh dạn trao đổi một số kĩ thuật xung quanh loại bài toán này.

### 1. Giới hạn của dãy số

Đối với giới hạn của dãy số bằng vô cực ta nên biến đổi thành giới hạn dạng $\lim n^k f(n)$, trong đó $\lim f(n) = a \; (a \ne 0), \; k \in \mathbb{N}^*$. Khi đó

$$\lim n^k f(n) = \begin{cases} +\infty & \text{khi } a > 0 \\ -\infty & \text{khi } a < 0. \end{cases}$$

**Bài toán 1.** *Tìm các giới hạn sau:*
a) $\lim\left(-2n^3 + n^2 + \sqrt{3n - 1} - 10\right)$;
b) $\lim\dfrac{2n^2 + n - 1}{n - 4}$; *(Ghi chú: trong đề bài in mẫu là $-3n^3+n-4$, còn lời giải tính với mẫu $n - 4$.)*
c) $\lim\left(\sqrt{4n^2 + n - 3} - n\right)$.

**Lời giải.**
a) Đặt lũy thừa của $n$ với số mũ cao nhất làm thừa số chung. Ta có

$$\lim\left(-2n^3 + n^2 + \sqrt{3n - 1} - 10\right) = \lim n^3\left(-2 + \frac{1}{n} + \sqrt{\frac{3}{n^5} - \frac{1}{n^6}} - \frac{10}{n^3}\right).$$

Vì $\lim n^3 = +\infty$ và $\lim\left(-2 + \dfrac{1}{n} + \sqrt{\dfrac{3}{n^5} - \dfrac{1}{n^6}} - \dfrac{10}{n^3}\right) = -2 < 0$ nên $\lim\left(-2n^3 + n^2 + \sqrt{3n - 1} - 10\right) = -\infty$.

b) Đặt như câu a) cho tử và mẫu số. Ta có

$$\lim\frac{2n^2 + n - 1}{n - 4} = \lim\frac{n^2\left(2 + \dfrac{1}{n} - \dfrac{1}{n^2}\right)}{n\left(1 - \dfrac{4}{n}\right)} = \lim n\left(\frac{2 + \dfrac{1}{n} - \dfrac{1}{n^2}}{1 - \dfrac{4}{n}}\right) = +\infty,$$

vì $\lim n = +\infty$ và $\lim\dfrac{2 + \frac{1}{n} - \frac{1}{n^2}}{1 - \frac{4}{n}} = 2 > 0$.

c) Bài này theo thói quen làm bằng cách nhân và chia cho biểu thức liên hợp $\left(\sqrt{4n^2+n-3}+n\right)$, nhưng ta có thể giải bằng cách nhanh gọn hơn như sau:

$$\lim\left(\sqrt{4n^2 + n - 3} - n\right) = \lim n\left(\sqrt{4 + \frac{1}{n} - \frac{3}{n^2}} - 1\right) = +\infty. \quad \square$$

### 2. Giới hạn hàm số

- Đối với giới hạn của hàm số tại vô cực và có kết quả bằng vô cực, ta nên biến đổi đưa về dạng $\lim_{x \to \pm\infty} x^k f(x)$, trong đó $\lim_{x \to \pm\infty} f(x) = a \; (a \ne 0), \; k \in \mathbb{N}^*$. Khi đó

$$\lim_{x \to +\infty} x^k f(x) = \begin{cases} +\infty & \text{khi } a > 0 \\ -\infty & \text{khi } a < 0, \end{cases} \qquad \lim_{x \to -\infty} x^k f(x) = \begin{cases} +\infty & \text{khi } a > 0, k \text{ chẵn hoặc } a < 0, k \text{ lẻ} \\ -\infty & \text{khi } a > 0, k \text{ lẻ hoặc } a < 0, k \text{ chẵn}. \end{cases}$$

**Bài toán 2.** *Tìm các giới hạn sau:*
a) $\lim_{x \to -\infty} \dfrac{x^3 + x + 1}{1 - x - x^2}$;
b) $\lim_{x \to -\infty} \left(\sqrt{1 - 3x} + x\right)$.

**Lời giải.**
a) Ta có

$$\lim_{x \to -\infty} \frac{x^3 + x + 1}{1 - x - x^2} = \lim_{x \to -\infty} \frac{x^3\left(1 + \dfrac{1}{x^2} + \dfrac{1}{x^3}\right)}{x^2\left(\dfrac{1}{x^2} - \dfrac{1}{x} - 1\right)} = \lim_{x \to -\infty} x\left(\frac{1 + \dfrac{1}{x^2} + \dfrac{1}{x^3}}{\dfrac{1}{x^2} - \dfrac{1}{x} - 1}\right) = +\infty,$$

vì $\lim_{x\to-\infty} x = -\infty$ và $\lim_{x\to-\infty} \dfrac{1 + \frac{1}{x^2} + \frac{1}{x^3}}{\frac{1}{x^2} - \frac{1}{x} - 1} = -1 < 0$.

b) Ta có

$$\lim_{x \to -\infty} \left(\sqrt{1 - 3x} + x\right) = \lim_{x \to -\infty} x\left(-\sqrt{\frac{1}{x^2} - \frac{3}{x}} + 1\right) = -\infty.$$

Ở đây chú ý do $x \to -\infty$ nên $x < 0$ và $\sqrt{f(x)} = x\left(-\sqrt{\dfrac{f(x)}{x^2}}\right)$. $\square$

- Đối với giới hạn một bên của hàm số nên đưa về dạng $\lim_{x \to c^+} \dfrac{1}{x-c}f(x)$, $\lim_{x \to c^-} \dfrac{1}{x-c}f(x)$ trong đó $\lim_{x \to c} f(x) = a \; (a \ne 0)$.

**Bài toán 3.** *Tìm các giới hạn sau:*
a) $\lim_{x \to 1^+} \dfrac{2x - 6}{x^2 - 3x + 2}$;
b) $\lim_{x \to 2^-} \dfrac{x^2 - x + 1}{x^3 - 3x - 2}$.

**Lời giải.**
a) Phân tích mẫu số thành tích có chứa nhân tử $(x - 1)$. Ta có

$$\lim_{x \to 1^+} \frac{2x - 6}{x^2 - 3x + 2} = \lim_{x \to 1^+} \frac{2x - 6}{(x - 1)(x - 2)} = \lim_{x \to 1^+} \frac{1}{x - 1}\left(\frac{2x - 6}{x - 2}\right) = +\infty,$$

vì $\lim_{x \to 1^+} \dfrac{1}{x-1} = +\infty$, $\lim_{x \to 1^+} \dfrac{2x-6}{x-2} = 4 > 0$.

b) Ta có

$$\lim_{x \to 2^-} \frac{x^2 - x + 1}{x^3 - 3x - 2} = \lim_{x \to 2^-} \frac{x^2 - x + 1}{(x - 2)(x + 1)^2} = \lim_{x \to 2^-} \frac{1}{x - 2}\cdot\frac{x^2 - x + 1}{x^2 + 2x + 1} = -\infty,$$

vì $\lim_{x \to 2^-} \dfrac{1}{x-2} = -\infty$, $\lim_{x \to 2^-} \dfrac{x^2-x+1}{x^2+2x+1} = \dfrac{1}{3} > 0$. $\square$

### Bài tập luyện tập

*Tìm các giới hạn sau:*

1. a) $\lim\dfrac{\sqrt{2n^2 + n + 1} - n}{\sqrt{1 + n} + 1}$; \quad b) $\lim\left(\sqrt{4n^2 + n - 2} + \sqrt{n^2 + 1} - \sqrt{8n^2 - n}\right)$.
2. a) $\lim_{x \to 1^-} \dfrac{x^3 - 1}{x^3 - x^2 - x + 1}$; \quad b) $\lim_{x \to 2^+} \dfrac{x^2 - 3x + 2}{\sqrt{x^2 + 5} - 3}$; \quad c) $\lim_{x \to -\infty} \dfrac{1 + x + x^2}{\sqrt{1 - x} + 2}$; \quad d) $\lim_{x \to 1^+} \dfrac{\sqrt{x + 3} - \sqrt[3]{7x + 1}}{x^2 - 2x + 1}$.
