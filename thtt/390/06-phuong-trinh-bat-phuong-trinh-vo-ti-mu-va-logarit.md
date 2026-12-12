---
layout: thtt_article
title: "Phương trình, bất phương trình vô tỉ, mũ và lôgarit"
slug: "06-phuong-trinh-bat-phuong-trinh-vo-ti-mu-va-logarit"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Nguyễn Anh Dũng (Hà Nội)"
issue: 390
month: "12"
year: 2009
magazine_pages: "7–9"
pages: "7–9"
lang: vi
permalink: /thtt/390/06-phuong-trinh-bat-phuong-trinh-vo-ti-mu-va-logarit/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/390/photos/banner-dai-hoc.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*Trong các đề thi tuyển sinh vào các trường Đại học và Cao đẳng thường xuyên có bài về phương trình (PT), bất phương trình (BPT) vô tỉ hoặc mũ, lôgarit. Những bài toán thuộc loại này có thể ở dạng cơ bản dành cho học sinh trung bình nhưng cũng có thể là một câu khó để phân loại học sinh. Bài viết này giúp các bạn hệ thống lại các dạng toán thường gặp và những lưu ý cần thiết khi giải chúng. Trong các thí dụ, bạn đọc tự tính ra đáp số khi cách giải đã rõ ràng.*

## I. PHƯƠNG TRÌNH, BẤT PHƯƠNG TRÌNH VÔ TỈ

### 1. Phương pháp biến đổi tương đương

*Lưu ý 1.* Khi giải BPT có chứa căn bậc hai, sau khi biến đổi, ta thường đưa về một trong hai dạng sau:

- BPT $\sqrt{f(x)} < g(x) \Leftrightarrow \begin{cases} f(x) \ge 0 \\ g(x) > 0 \\ f(x) < g^2(x). \end{cases}$
- BPT $\sqrt{f(x)} > g(x) \Leftrightarrow \left[\begin{array}{l} \begin{cases} g(x) < 0 \\ f(x) \ge 0 \end{cases} \\ \begin{cases} g(x) \ge 0 \\ f(x) > g^2(x). \end{cases} \end{array}\right.$

#### Thí dụ 1
*Giải bất phương trình* $\sqrt{x - 1} - \sqrt{x - 2} > \sqrt{x - 3}$.

**Cách giải.** ĐK $x \ge 3$. BPT tương đương với

$$\sqrt{x - 1} > \sqrt{x - 3} + \sqrt{x - 2} \Leftrightarrow 2\sqrt{(x - 3)(x - 2)} < 4 - x \Leftrightarrow \begin{cases} 3 \le x < 4 \\ 4(x - 3)(x - 2) < (4 - x)^2. \end{cases}$$

Giải hệ trên, ta tìm được nghiệm của BPT đã cho.

### 2. Phương pháp đặt ẩn số phụ

*Lưu ý 2.* Khi giải PT $\sqrt[3]{ax + b} + \sqrt{cx + d} = m$, ta đặt $u = \sqrt[3]{ax + b}$; $v = \sqrt{cx + d} \ge 0$. Ta được hệ PT

$$\begin{cases} u + v = m \\ \dfrac{u^3 - b}{a} = \dfrac{v^2 - d}{c}. \end{cases}$$

#### Thí dụ 2
*Giải phương trình* $\sqrt[3]{x + 5} + \sqrt{4 - x} = 3$.

**Cách giải.** Đặt $u = \sqrt[3]{x + 5}$; $v = \sqrt{4 - x} \ge 0$. Ta được

$$\begin{cases} u + v = 3 \\ u^3 + v^2 = 9 \end{cases} \Leftrightarrow \begin{cases} v = 3 - u \\ u^3 + (3 - u)^2 = 9. \end{cases}$$

Tìm được $u, v$. Từ đó suy ra $x$.

## II. PHƯƠNG TRÌNH, BẤT PHƯƠNG TRÌNH MŨ VÀ LÔGARIT

### 1. Phương pháp lôgarit hóa

*Lưu ý 3.* Khi giải PT dạng $a^u b^v = c$, trong đó $a, b, c > 0$; còn $u, v$ là các biểu thức có chứa ẩn số ta thường lôgarit đưa về $u + v\log_a b = \log_a c$.

#### Thí dụ 3
*Giải phương trình* $3^{x^2 - 2} \cdot 4^{\frac{2x - 3}{x}} = 18$.

**Lời giải.** ĐK $x \ne 0$. PT đã cho tương đương với

$$\log_3\left(3^{x^2 - 2} \cdot 4^{\frac{2x - 3}{x}}\right) = \log_3 18 \Leftrightarrow x^2 - 2 + \frac{4x - 6}{x}\log_3 2 = 2 + \log_3 2$$

$$\Leftrightarrow x^2 - 4 + \frac{3(x - 2)}{x}\log_3 2 = 0 \Leftrightarrow (x - 2)\left(x^2 + 2x + 3\log_3 2\right) = 0.$$

Tìm được $x = 2$. $\square$

### 2. Sử dụng công thức biến đổi lôgarit để đưa về cùng cơ số

*Lưu ý 4.* Trong PT lôgarit mà cơ số và biểu thức dưới dấu lôgarit đều có dạng $a^\alpha x^\beta$ thì ta sử dụng công thức biến đổi lôgarit để đưa tất cả các số hạng về cùng cơ số $a$. Sau đó đặt $t = \log_a x$.

#### Thí dụ 4
*Giải phương trình* $\log_{2x}\left(\dfrac{x^3}{2}\right) + \log_{\sqrt{2}}\left(\dfrac{2}{\sqrt{x}}\right) = 2$.

**Lời giải.** ĐK $x > 0$; $x \ne \dfrac{1}{2}$. Ta có

$$\frac{\log_2\left(\dfrac{x^3}{2}\right)}{\log_2 2x} + 2\log_2\left(\frac{2}{\sqrt{x}}\right) = 2 \Leftrightarrow \frac{3\log_2 x - 1}{1 + \log_2 x} + 2\left(1 - \frac{1}{2}\log_2 x\right) = 2.$$

Đặt $t = \log_2 x$ ($t \ne -1$). Ta được PT $\dfrac{3t - 1}{t + 1} - t = 0$. Tìm được $t = 1$ nên $x = 2$. $\square$

### 3. Phương trình có chứa các căn thức liên hợp

*Lưu ý 5.* Khi giải PT (BPT) mũ mà cơ số có căn thức là liên hợp của nhau, ta tìm cách đưa về trường hợp tích các cơ số bằng $1$. Đặt ẩn số phụ để đưa về một PT bậc hai.

#### Thí dụ 5
*Giải bất phương trình* $(\sqrt{10} + 1)^{\log_3 x} - (\sqrt{10} - 1)^{\log_3 x} \ge \dfrac{2x}{3}$.

**Lời giải.** ĐK $x > 0$.

$$\text{BPT} \Leftrightarrow (\sqrt{10} + 1)^{\log_3 x} - (\sqrt{10} - 1)^{\log_3 x} \ge \frac{2}{3} \cdot 3^{\log_3 x} \Leftrightarrow \left(\frac{\sqrt{10} + 1}{3}\right)^{\log_3 x} - \left(\frac{\sqrt{10} - 1}{3}\right)^{\log_3 x} \ge \frac{2}{3}.$$

Đặt $t = \left(\dfrac{\sqrt{10} + 1}{3}\right)^{\log_3 x}$ ($t > 0$), ta được

$$t - \frac{1}{t} \ge \frac{2}{3} \Leftrightarrow 3t^2 - 2t - 1 \ge 0 \Leftrightarrow (3t + 1)(t - 1) \ge 0 \Leftrightarrow t \ge 1.$$

Do đó tìm được $x \ge 1$. $\square$

### 4. Chuyển BPT lôgarit về BPT mũ

*Lưu ý 6.* Khi giải BPT lôgarit mà hai vế cơ số khác nhau, sau khi biến đổi, rút gọn ta đặt một vế bằng $t$, sau đó biến đổi về một BPT mũ. Đối với PT ta cũng làm tương tự.

#### Thí dụ 6
*Giải bất phương trình* $\log_4(x^2 - x - 8) \le 1 + \log_3 x$.

**Lời giải.** ĐK $x > 4$. Đặt $t = \log_3 x \Leftrightarrow x = 3^t$. BPT trở thành

$$\log_4(9^t - 3^t - 8) \le 1 + t \Leftrightarrow 9^t \le 4 \cdot 4^t + 3^t + 8 \Leftrightarrow 1 \le 4\left(\frac{4}{9}\right)^t + \left(\frac{1}{3}\right)^t + 8\left(\frac{1}{9}\right)^t.$$

Hàm số $f(t) = 4\left(\dfrac{4}{9}\right)^t + \left(\dfrac{1}{3}\right)^t + 8\left(\dfrac{1}{9}\right)^t$ nghịch biến và $f(2) = 1$. BPT trở thành $f(2) \le f(t) \Leftrightarrow t \le 2$. Tìm được $4 < x \le 9$. *(Bản in ghi $4 < x \le 8$.)* $\square$

### 5. Phương trình hỗn hợp

*Lưu ý 7.* Nếu trong PT có chứa $\log_a x$ trên số mũ và các số hạng dạng $x^\alpha$ thì ta có thể đặt $t = \log_a x \Leftrightarrow x = a^t$ để chuyển về PT mũ.

#### Thí dụ 7
*Giải bất phương trình* $3^{2\log_2 x} - 2x^{1 + \log_2 3} - 8x^2 \le 0$.

**Lời giải.** ĐK $x > 0$. BPT $\Leftrightarrow 9^{\log_2 x} - 2 \cdot 6^{\log_2 x} - 8x^2 \le 0$. Đặt $t = \log_2 x \Leftrightarrow x = 2^t$. Ta được BPT

$$9^t - 2 \cdot 6^t - 8 \cdot 4^t \le 0 \Leftrightarrow \left(\frac{9}{4}\right)^t - 2\left(\frac{3}{2}\right)^t - 8 \le 0.$$

Đặt $u = \left(\dfrac{3}{2}\right)^t$ (với $u > 0$) ta được $u^2 - 2u - 8 \le 0$. Từ đó tìm được nghiệm của BPT đã cho. $\square$

## III. MỘT SỐ BÀI TOÁN SỬ DỤNG ĐẠO HÀM

### 1. Giải phương trình, bất phương trình

*Lưu ý 8.* Nếu hàm số $f(x)$ đồng biến (hoặc nghịch biến) trong khoảng $(a; b)$ và $f(x_0) = 0$; $x_0 \in (a; b)$ thì trong khoảng $(a; b)$: PT $f(x) = 0$ có một nghiệm $x = x_0$; BPT $f(x) > 0 \Leftrightarrow x_0 < x < b$ (hoặc $a < x < x_0$). $\square$

#### Thí dụ 8
*Giải bất phương trình* $2^{\log_3 x} + \left(\dfrac{1}{2}\right)^{\log_x 3} \ge \dfrac{5}{2}$.

**Lời giải.** ĐK $x > 0$; $x \ne 1$. Đặt $t = \log_3 x \Rightarrow \log_x 3 = \dfrac{1}{t}$. BPT trở thành $2^t + 2^{-\frac{1}{t}} \ge \dfrac{5}{2}$.

Xét hàm số $f(t) = 2^t + 2^{-\frac{1}{t}}$; $t \ne 0$. Dễ thấy $f(-1) = f(1) = \dfrac{5}{2}$. Ta có

$$f'(t) = \left(2^t + \frac{2^{-\frac{1}{t}}}{t^2}\right)\ln 2 > 0;$$

hàm số $f(t)$ đồng biến trong mỗi khoảng $(-\infty; 0)$ và $(0; +\infty)$.

Do đó BPT $f(t) \ge \dfrac{5}{2} \Leftrightarrow \left[\begin{array}{l} -1 \le t < 0 \\ t \ge 1. \end{array}\right.$ Vậy $\left[\begin{array}{l} \dfrac{1}{3} \le x < 1 \\ x \ge 3. \end{array}\right.$ $\square$

### 2. Biện luận phương trình

*Lưu ý 9.* Giả sử một PT phụ thuộc tham số $m$, việc tìm điều kiện để PT có nghiệm hoặc biện luận số nghiệm của PT, có thể làm như sau: biến đổi PT về dạng $m = f(x)$; khảo sát sự biến thiên của hàm số $f(x)$; suy ra kết quả bài toán.

#### Thí dụ 9
*Tìm $m$ để phương trình sau có nghiệm:*

$$2\sqrt{-x^2 - 2x + 3} - (m - 1)\left(\sqrt{x + 3} + \sqrt{1 - x}\right) + m + 1 = 0.$$

**Lời giải.** Đặt $t = \sqrt{x + 3} + \sqrt{1 - x}$; $x \in [-3; 1]$. Ta có $t^2 = 4 + 2\sqrt{(x + 3)(1 - x)} \Rightarrow 2\sqrt{-x^2 - 2x + 3} = t^2 - 4$.

Mà $2\sqrt{(x + 3)(1 - x)} \le (x + 3) + (1 - x) = 4 \Rightarrow 2 \le t \le 2\sqrt{2}$.

PT trở thành $t^2 - (m - 1)t + m - 3 = 0 \Rightarrow m = \dfrac{t^2 + t - 3}{t - 1} = f(t)$; $t \ne 1$.

$$f'(t) = \frac{t^2 - 2t + 2}{(t - 1)^2} > 0 \quad (\text{với } 2 \le t \le 2\sqrt{2}).$$

Hàm số $f(t)$ đồng biến trong các khoảng mà nó xác định. Vậy PT có nghiệm khi

$$f(2) \le m \le f(2\sqrt{2}) \Leftrightarrow 3 \le m \le \frac{-6 + 16\sqrt{2}}{7}. \quad \square$$

### BÀI TẬP TỰ LUYỆN

1. Giải phương trình $3^x = 2\log_3(2x + 1) + 1$.
2. Tìm $m$ để phương trình sau có hai nghiệm phân biệt: $e^x + \cos x = m + x - \dfrac{x^2}{2}$.
3. Giải bất phương trình $\dfrac{1}{x} + \dfrac{1}{\sqrt{5 - x^2}} \ge \dfrac{3}{2}$.
4. Giải bất phương trình $x^2 - 5 \le \sqrt{5 - x}$.
5. Giải bất phương trình $\log_7(1 + \sqrt{x} + x) \le \log_4 x$.
6. Giải phương trình $\log_2\sin x = 2\log_3\tan x$.
