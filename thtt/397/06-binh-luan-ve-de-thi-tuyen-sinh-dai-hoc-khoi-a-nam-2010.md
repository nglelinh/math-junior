---
layout: thtt_article
title: "Bình luận về Đề thi tuyển sinh đại học khối A, năm 2010"
slug: "06-binh-luan-ve-de-thi-tuyen-sinh-dai-hoc-khoi-a-nam-2010"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 397
month: "07"
year: 2010
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/397/06-binh-luan-ve-de-thi-tuyen-sinh-dai-hoc-khoi-a-nam-2010/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/397/photos/header-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*LTS. Đề thi tuyển sinh khối A năm 2010 bám sát chương trình phổ thông và Cấu trúc đề thi tuyển sinh của Bộ GD&ĐT, trong đó có một số ý mang tính phân loại học sinh. Dưới đây là phần hướng dẫn và nhận xét một số câu tương đối khó của thầy giáo Nguyễn Anh Dũng (Hà Nội).*

### Câu I
*Cho hàm số $y = x^3 - 2x^2 + (1-m)x + m \quad (1)$, $m$ là tham số thực.*
1) *Khảo sát sự biến thiên và vẽ đồ thị của hàm số khi $m = 1$.*
2) *Tìm $m$ để đồ thị của hàm số (1) cắt trục hoành tại ba điểm phân biệt có hoành độ $x_1, x_2, x_3$ thoả mãn điều kiện $x_1^2 + x_2^2 + x_3^2 < 4$.*

**Hướng dẫn.**
1) Bạn đọc tự giải.
2) PT hoành độ giao điểm của (1) với trục hoành có dạng

$$x^3 - 2x^2 + (1-m)x + m = 0 \Leftrightarrow (x-1)(x^2 - x - m) = 0.$$

Điều kiện bài toán được thoả mãn khi PT $x^2 - x - m = 0$ (2) có hai nghiệm $x_1, x_2$ phân biệt khác $1$ sao cho $x_1^2 + x_2^2 < 3 \Leftrightarrow (x_1 + x_2)^2 - 2x_1x_2 < 3$.

Điều kiện là

$$\begin{cases} \Delta = 1 + 4m > 0 \\ m \ne 0 \\ 1 + 2m < 3 \end{cases} \Leftrightarrow -\frac{1}{4} < m < 1 \text{ và } m \ne 0.$$

*Nhận xét.* Đây là bài tập cơ bản về ứng dụng định lí Viète đối với PT bậc hai. Tuy nhiên thí sinh dễ thiếu điều kiện $m \ne 0$ (để các nghiệm của PT (2) khác $1$).

**Bài luyện tập.** Cho hàm số $y = x^3 + (2m+1)x^2 + (3m-2)x + m - 2$. Tìm $m$ để đồ thị của hàm số cắt trục hoành tại ba điểm phân biệt có hoành độ $x_1, x_2, x_3$ thoả mãn điều kiện $x_1^2 + x_2^2 + x_3^2 > 3$.

### Câu II. 1
*Giải phương trình*

$$\frac{(1 + \sin x + \cos 2x)\sin\left(x + \dfrac{\pi}{4}\right)}{1 + \tan x} = \frac{1}{\sqrt{2}}\cos x.$$

**Hướng dẫn.** ĐK $\cos x \ne 0;\; \tan x \ne -1$. Thay $\sqrt{2}\sin\left(x + \dfrac{\pi}{4}\right) = \sin x + \cos x$, $1 + \tan x = \dfrac{\sin x + \cos x}{\cos x}$, rồi rút gọn, ta được PT

$$2\sin^2 x - \sin x - 1 = 0 \Leftrightarrow \sin x = -\frac{1}{2};\quad \sin x = 1 \text{ (loại)}.$$

**Đáp số.** $x = -\dfrac{\pi}{6} + k2\pi;\; x = \dfrac{7\pi}{6} + k2\pi \; (k \in \mathbb{Z})$.

*Nhận xét.* Thí sinh dễ bị mất điểm vì không loại nghiệm $\sin x = 1$.

**Bài luyện tập.** Giải phương trình

$$\frac{(\sin x + \cos x)^2 - 2\sin^2 x}{1 + \cot^2 x} = \frac{1}{\sqrt{2}}\left(\sin\left(\frac{\pi}{4} - x\right) - \sin\left(\frac{\pi}{4} - 3x\right)\right).$$

### Câu II. 2
*Giải bất phương trình*

$$\frac{x - \sqrt{x}}{1 - \sqrt{2(x^2 - x + 1)}} \ge 1.$$

**Hướng dẫn.** ĐK $x \ge 0$. Để ý rằng $2(x^2 - x + 1) > 1 \; (\forall x \in \mathbb{R}) \Rightarrow 1 - \sqrt{2(x^2 - x + 1)} < 0$ (3).

BPT đã cho tương đương với

$$x - \sqrt{x} \le 1 - \sqrt{2(x^2 - x + 1)}. \tag{4}$$

Nhận thấy BPT không thoả mãn với $x = 0$. Với $x > 0$, chia cả hai vế của BPT (4) cho $\sqrt{x}$ và biến đổi, ta được

$$\sqrt{x} - \frac{1}{\sqrt{x}} \le 1 - \sqrt{2\left(x + \frac{1}{x} - 1\right)}.$$

Đặt $t = \sqrt{x} - \dfrac{1}{\sqrt{x}}$, lúc đó $x + \dfrac{1}{x} = t^2 + 2$. BPT (4) trở thành

$$\sqrt{2(t^2 + 1)} \le 1 - t \Leftrightarrow \begin{cases} t \le 1 \\ 2(t^2 + 1) \le t^2 - 2t + 1 \end{cases} \Leftrightarrow \begin{cases} t \le 1 \\ (t+1)^2 \le 0 \end{cases} \Leftrightarrow t = -1.$$

Ta được $\sqrt{x} - \dfrac{1}{\sqrt{x}} = -1$. Giải PT này, ta được nghiệm $x = \dfrac{3 - \sqrt{5}}{2}$.

*Nhận xét.*
1) Đây là bài toán tương đối khó. Trước hết thí sinh phải nhận ra BĐT (3) để chuyển về BPT (4), sau đó chia hai vế cho $\sqrt{x}$ và đặt ẩn phụ $t = \sqrt{x} - \dfrac{1}{\sqrt{x}}$ để đưa về $(t+1)^2 \le 0 \Leftrightarrow t = -1$.
2) Để giải lớp các bài toán dạng này, khi $x > 0$, đặt $t = \sqrt{x} - \dfrac{1}{\sqrt{x}}$ thì $t \in \mathbb{R}$ và $x + \dfrac{1}{x} = t^2 + 2$; còn nếu đặt $t = \sqrt{x} + \dfrac{1}{\sqrt{x}}$ thì $t \ge 2$ và $x + \dfrac{1}{x} = t^2 - 2$.

**Bài luyện tập.** Giải bất phương trình $x^2 + x + 1 > 3\sqrt{x(x+1)}$.

### Câu III
*Tính tích phân*

$$I = \int_0^1 \frac{x^2 + e^x + 2x^2 e^x}{1 + 2e^x}\,\mathrm{d}x.$$

**Hướng dẫn.** Ta có

$$I = \int_0^1 \left(x^2 + \frac{e^x}{1 + 2e^x}\right)\mathrm{d}x = \int_0^1 x^2\,\mathrm{d}x + \frac{1}{2}\int_0^1 \frac{\mathrm{d}(1 + 2e^x)}{1 + 2e^x} = \left.\frac{x^3}{3}\right|_0^1 + \left.\frac{1}{2}\ln(1 + 2e^x)\right|_0^1 = \frac{1}{3} + \frac{1}{2}\ln\frac{1 + 2e}{3}.$$

*Nhận xét.* Đây là bài toán cơ bản. Tổng quát, với tích phân $I = \int \dfrac{f(e^x)}{ae^x + b}\,\mathrm{d}x$, ta có thể giải bằng cách đặt $t = ae^x + b$.

**Bài luyện tập.** Tính $I = \int_0^1 \dfrac{e^{2x} + 3e^x + 4}{e^x + 1}\,\mathrm{d}x$.

### Câu V
*Giải hệ phương trình*

$$\begin{cases} (4x^2 + 1)x + (y - 3)\sqrt{5 - 2y} = 0 \\ 4x^2 + y^2 + 2\sqrt{3 - 4x} = 7 \end{cases} \quad (x, y \in \mathbb{R}).$$

**Hướng dẫn.** ĐK $x \le \dfrac{3}{4};\; y \le \dfrac{5}{2}$.

Đặt $a = 2x;\; b = \sqrt{5 - 2y} \Rightarrow x = \dfrac{a}{2};\; y = \dfrac{5 - b^2}{2}$. Thay vào PT thứ nhất trong hệ, ta được

$$\frac{a(a^2 + 1)}{2} - \frac{b(b^2 + 1)}{2} = 0 \Rightarrow a^3 - b^3 + a - b = 0 \Leftrightarrow (a - b)(a^2 + ab + b^2 + 1) = 0. \tag{5}$$

Ta có $a^2 + ab + b^2 + 1 = \left(a + \dfrac{b}{2}\right)^2 + \dfrac{3b^2}{4} + 1 > 0$ nên từ (5) suy ra $a = b$. Do đó $2x = \sqrt{5 - 2y} \Rightarrow x \ge 0;\; y = \dfrac{5 - 4x^2}{2}$.

Thay vào PT thứ hai trong hệ và rút gọn, ta được

$$4x^4 - 6x^2 + 2\sqrt{3 - 4x} = \frac{3}{4}. \tag{6}$$

Xét hàm số $f(x) = 4x^4 - 6x^2 + 2\sqrt{3 - 4x}$. Ta có $f\left(\dfrac{1}{2}\right) = \dfrac{3}{4}$ và

$$f'(x) = 4x(4x^2 - 3) - \frac{4}{\sqrt{3 - 4x}} < 0, \quad \forall x \in \left(0; \frac{3}{4}\right).$$

Suy ra hàm số $f(x)$ liên tục, nghịch biến trong $\left(0; \dfrac{3}{4}\right)$, nên PT (6) có nghiệm duy nhất $x = \dfrac{1}{2}$, do đó $y = 2$.

**Đáp số.** Hệ có nghiệm duy nhất $(x; y) = \left(\dfrac{1}{2}; 2\right)$.

*Nhận xét.* Đây là bài toán khó. Thí sinh phải nhận ra PT thứ nhất có dạng $a^3 - b^3 + a - b = 0 \Leftrightarrow a = b$, rồi thế vào PT thứ hai để đưa về phương trình $f(x) = 0$ với $f(x)$ đơn điệu.

**Bài luyện tập.** Giải hệ phương trình

$$\begin{cases} (3 - x)\sqrt{2 - x} - 2y\sqrt{2y - 1} = 0 \\ 2\sqrt{2 - x} - \sqrt{(2y - 1)^3} = 1. \end{cases}$$
