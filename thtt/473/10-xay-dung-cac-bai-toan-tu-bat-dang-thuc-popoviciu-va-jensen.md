---
layout: thtt_article
title: "Xây dựng các bài toán từ bất đẳng thức Popoviciu và bất đẳng thức Jensen"
slug: 10-xay-dung-cac-bai-toan-tu-bat-dang-thuc-popoviciu-va-jensen
section: "Diễn đàn phương pháp giải toán"
author: "Nguyễn Việt Hùng (GV THPT chuyên KHTN, ĐHQG Hà Nội)"
issue: 473
month: "11"
year: 2016
magazine_pages: "29–34"
pages: [31, 32, 33, 34, 35, 36]
lang: vi
permalink: /thtt/473/10-xay-dung-cac-bai-toan-tu-bat-dang-thuc-popoviciu-va-jensen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/473/photos/header-dien-dan-ppgt.webp' | relative_url }}" alt="Chuyên mục Diễn đàn phương pháp giải toán">
</figure>

## I. Bất đẳng thức Popoviciu

Trước hết chúng ta nhắc lại một số định nghĩa và định lí cơ bản.

**Định nghĩa 1.** *Cho $\mathbb{I}$ là một tập con của $\mathbb{R}$. Một hàm số $f: \mathbb{I} \to \mathbb{R}$ được gọi là lồi trên $\mathbb{I}$ nếu bất đẳng thức*

$$f(\lambda x + (1 - \lambda)y) \le \lambda f(x) + (1 - \lambda)f(y)$$

*được thỏa mãn với mọi $x, y \in \mathbb{I}$ và $\lambda \in (0, 1)$.*

**Định lí 1.** *Cho $f: [a, b] \to \mathbb{R}$ là một hàm số liên tục. Khi đó, các khẳng định dưới đây là tương đương:*

a) $f\left(\dfrac{x + y}{2}\right) \le \dfrac{f(x) + f(y)}{2}$ với mọi $x, y \in [a, b]$.  
b) $f(\lambda x + (1 - \lambda)y) \le \lambda f(x) + (1 - \lambda)f(y)$ với mọi $x, y \in [a, b]$ và $\lambda \in (0, 1)$.  
c) $f\left(\dfrac{x_1 + x_2 + \cdots + x_n}{n}\right) \le \dfrac{f(x_1) + f(x_2) + \cdots + f(x_n)}{n}$ với mọi $n \in \mathbb{N}^*$ và $x_1, x_2, \ldots, x_n \in [a, b]$.  
d) $f(r_1 x_1 + r_2 x_2 + \cdots + r_n x_n) \le r_1 f(x_1) + r_2 f(x_2) + \cdots + r_n f(x_n)$ với mọi $x_1, x_2, \ldots, x_n \in [a, b]$ và $r_1, r_2, \ldots, r_n \in \mathbb{Q}^+$ với $r_1 + r_2 + \cdots + r_n = 1$.  
e) $f(\alpha_1 x_1 + \alpha_2 x_2 + \cdots + \alpha_n x_n) \le \alpha_1 f(x_1) + \alpha_2 f(x_2) + \cdots + \alpha_n f(x_n)$ với mọi $x_1, x_2, \ldots, x_n \in [a, b]$ và $\alpha_1, \alpha_2, \ldots, \alpha_n > 0$ với $\alpha_1 + \alpha_2 + \cdots + \alpha_n = 1$.

*Nhận xét 1.* Phần (e) của định lí trên chính là bất đẳng thức Jensen suy rộng (weighted Jensen's inequality).

Định lí sau đây là điều kiện đủ cho một hàm số lồi:

**Định lí 2.** *Cho $f: [a, b] \to \mathbb{R}$ là một hàm số liên tục và có đạo hàm đến cấp hai trong $(a, b)$. Khi đó, nếu $f''(x) \ge 0$ với mọi $x \in (a, b)$ thì $f$ là hàm lồi trên $(a, b)$.* *(Lưu ý: Nhiều tài liệu tiếng Việt quan niệm hàm lồi theo nghĩa ngược lại, tức là $f''(x) \le 0$ với mọi $x \in (a, b)$; điều này trái ngược với phần lớn các tài liệu toán trên thế giới.)*

*Chứng minh.* Giả sử $x, y$ là hai điểm bất kì thuộc $[a, b]$ với $x < y$. Khi đó, với mọi $\lambda \in (0, 1)$ ta có $x < \lambda x + (1 - \lambda)y < y$. Theo định lí Lagrange thì tồn tại $\xi \in (x, \lambda x + (1 - \lambda)y)$ và $\eta \in (\lambda x + (1 - \lambda)y, y)$ sao cho:

$$f'(\xi) = \frac{f(\lambda x + (1 - \lambda)y) - f(x)}{\lambda x + (1 - \lambda)y - x} = \frac{f(\lambda x + (1 - \lambda)y) - f(x)}{(1 - \lambda)(y - x)},$$

$$f'(\eta) = \frac{f(y) - f(\lambda x + (1 - \lambda)y)}{y - \lambda x - (1 - \lambda)y} = \frac{f(y) - f(\lambda x + (1 - \lambda)y)}{\lambda(y - x)}.$$

Vì $f''(x) \ge 0$ với mọi $x \in (a, b)$ nên $f'(x)$ là hàm đồng biến trên $(a, b)$. Do đó $f'(\xi) \le f'(\eta)$. Tức là ta có:

$$\frac{f(\lambda x + (1 - \lambda)y) - f(x)}{(1 - \lambda)(y - x)} \le \frac{f(y) - f(\lambda x + (1 - \lambda)y)}{\lambda(y - x)}.$$

Nhưng điều này tương đương với $f(\lambda x + (1 - \lambda)y) \le \lambda f(x) + (1 - \lambda)f(y)$. Điều này chứng tỏ $f$ là hàm lồi trên $(a, b)$.

Năm 1965 nhà toán học người Rumani là T. Popoviciu đã chứng minh được kết quả sau đây:

**Định lí 3 (Popoviciu).** *Nếu $f$ là một hàm số lồi trên khoảng (đoạn) $\mathbb{I}$ thì với mọi $x, y, z \in \mathbb{I}$ ta có*

$$f(x) + f(y) + f(z) + 3f\left(\frac{x + y + z}{3}\right) \ge 2f\left(\frac{x + y}{2}\right) + 2f\left(\frac{y + z}{2}\right) + 2f\left(\frac{z + x}{2}\right).$$

*Chứng minh.* Do tính đối xứng của các biến nên ta có thể giả sử $x \le y \le z$. Chúng ta xét hai trường hợp:

- Nếu $y \ge \dfrac{x + y + z}{3}$ thì $\dfrac{z + x}{2}, \dfrac{x + y}{2} \in \left[x, \dfrac{x + y + z}{3}\right]$. Khi đó, tồn tại hai số $\lambda_1, \lambda_2 \in [0, 1]$ sao cho

$$\begin{cases} \dfrac{z + x}{2} = (1 - \lambda_1)x + \lambda_1 \dfrac{x + y + z}{3}, \\ \dfrac{x + y}{2} = (1 - \lambda_2)x + \lambda_2 \dfrac{x + y + z}{3}, \\ \lambda_1 + \lambda_2 = \dfrac{3}{2}. \end{cases}$$

Sử dụng bất đẳng thức Jensen ta được

$$f\left(\frac{x + y}{2}\right) + f\left(\frac{y + z}{2}\right) + f\left(\frac{z + x}{2}\right) \le (1 - \lambda_2)f(x) + \lambda_2 f\left(\frac{x + y + z}{3}\right) + \frac{f(y) + f(z)}{2} + (1 - \lambda_1)f(x) + \lambda_1 f\left(\frac{x + y + z}{3}\right)$$

$$= \frac{f(x) + f(y) + f(z)}{2} + \frac{3}{2}f\left(\frac{x + y + z}{3}\right).$$

- Nếu $y \le \dfrac{x + y + z}{3}$ thì $\dfrac{z + x}{2}, \dfrac{y + z}{2} \in \left[\dfrac{x + y + z}{3}, z\right]$. Khi đó, tồn tại hai số $\mu_1, \mu_2 \in [0, 1]$ sao cho

$$\begin{cases} \dfrac{z + x}{2} = (1 - \mu_1)z + \mu_1 \dfrac{x + y + z}{3}, \\ \dfrac{y + z}{2} = (1 - \mu_2)z + \mu_2 \dfrac{x + y + z}{3}, \\ \mu_1 + \mu_2 = \dfrac{3}{2}. \end{cases}$$

Áp dụng bất đẳng thức Jensen chúng ta có

$$f\left(\frac{x + y}{2}\right) + f\left(\frac{y + z}{2}\right) + f\left(\frac{z + x}{2}\right) \le \frac{f(x) + f(y)}{2} + (1 - \mu_2)f(z) + \mu_2 f\left(\frac{x + y + z}{3}\right) + (1 - \mu_1)f(z) + \mu_1 f\left(\frac{x + y + z}{3}\right)$$

$$= \frac{f(x) + f(y) + f(z)}{2} + \frac{3}{2}f\left(\frac{x + y + z}{3}\right).$$

## II. Ứng dụng bất đẳng thức Popoviciu để xây dựng các bài toán

- Xét hàm số $f(x) = \dfrac{1}{x^n}$ có $f''(x) = \dfrac{n(n + 1)}{x^{n+2}} > 0$ với mọi $x > 0$. Do đó $f$ là hàm lồi trên khoảng $(0, +\infty)$. Theo bất đẳng thức Popoviciu ta có

$$\frac{1}{a^n} + \frac{1}{b^n} + \frac{1}{c^n} + 3\left(\frac{3}{a + b + c}\right)^n \ge 2\left(\frac{2}{a + b}\right)^n + 2\left(\frac{2}{b + c}\right)^n + 2\left(\frac{2}{c + a}\right)^n,$$

trong đó $a, b, c > 0$. Trường hợp $n = 1$, ta có một kết quả khá đẹp:

$$\frac{1}{a} + \frac{1}{b} + \frac{1}{c} + \frac{9}{a + b + c} \ge \frac{4}{a + b} + \frac{4}{b + c} + \frac{4}{c + a}.$$

Kết quả này tương đương với bất đẳng thức quen thuộc sau đây:

$$\frac{b + c}{a} + \frac{c + a}{b} + \frac{a + b}{c} \ge 4\left(\frac{a}{b + c} + \frac{b}{c + a} + \frac{c}{a + b}\right).$$

Tương tự, với mọi $a, b, c > 0$ và mọi số nguyên dương $n \ge 2$, chúng ta có

$$a^n + b^n + c^n + 3\left(\frac{a + b + c}{3}\right)^n \ge 2\left(\frac{a + b}{2}\right)^n + 2\left(\frac{b + c}{2}\right)^n + 2\left(\frac{c + a}{2}\right)^n.$$

- Xét hàm số $f(x) = e^x$ có $f''(x) = e^x > 0$ với mọi $x \in \mathbb{R}$ nên $f$ là hàm lồi trên $\mathbb{R}$. Do đó với mọi $x, y, z \in \mathbb{R}$ ta có

$$e^x + e^y + e^z + 3e^{\frac{x + y + z}{3}} \ge 2e^{\frac{x + y}{2}} + 2e^{\frac{y + z}{2}} + 2e^{\frac{z + x}{2}}.$$

Từ bất đẳng thức này, thay bộ $(x, y, z)$ bởi $(\ln a, \ln b, \ln c)$ với $a, b, c > 0$, ta được

$$a + b + c + 3\sqrt[3]{abc} \ge 2(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}).$$

*Nhận xét 2.* Bất đẳng thức này cũng có thể được chứng minh nhờ bất đẳng thức Schur.

- Xét hàm $f(x) = -\ln x$ có $f''(x) = \dfrac{1}{x^2} > 0$ với mọi $x > 0$. Suy ra $f$ là hàm lồi trên $(0, +\infty)$. Do đó với mọi $x, y, z > 0$ ta có

$$\ln x + \ln y + \ln z + 3\ln\frac{x + y + z}{3} \le 2\ln\frac{x + y}{2} + 2\ln\frac{y + z}{2} + 2\ln\frac{z + x}{2}$$

$$\Leftrightarrow \ln(xyz) + 3\ln\frac{x + y + z}{3} \le 2\ln\frac{(x + y)(y + z)(z + x)}{8} \Leftrightarrow xyz \cdot \left(\frac{x + y + z}{3}\right)^3 \le \left(\frac{(x + y)(y + z)(z + x)}{8}\right)^2.$$

- Xét hàm $f(x) = -\sqrt[n]{x}$ ($n \ge 2$) có $f''(x) = \dfrac{n - 1}{n^2}x^{\frac{1 - 2n}{n}} > 0$ với mọi $x > 0$. Suy ra $f$ là hàm lồi trên $(0, +\infty)$. Do vậy với mọi $a, b, c > 0$ ta có

$$\sqrt[n]{a} + \sqrt[n]{b} + \sqrt[n]{c} + 3\sqrt[n]{\frac{a + b + c}{3}} \le 2\sqrt[n]{\frac{a + b}{2}} + 2\sqrt[n]{\frac{b + c}{2}} + 2\sqrt[n]{\frac{c + a}{2}}.$$

Trường hợp $n = 2$, ta có kết quả

$$\sqrt{a} + \sqrt{b} + \sqrt{c} + \sqrt{3(a + b + c)} \le \sqrt{2(a + b)} + \sqrt{2(b + c)} + \sqrt{2(c + a)}.$$

- Xét hàm số $f(x) = \dfrac{1}{\sqrt[n]{x}}$ có $f''(x) = \dfrac{n + 1}{n^2 x^{\frac{1}{n} + 2}} > 0$ với mọi $x > 0$. Do đó với mọi $a, b, c > 0$ ta có

$$\frac{1}{\sqrt[n]{a}} + \frac{1}{\sqrt[n]{b}} + \frac{1}{\sqrt[n]{c}} + 3\sqrt[n]{\frac{3}{a + b + c}} \ge 2\sqrt[n]{\frac{2}{a + b}} + 2\sqrt[n]{\frac{2}{b + c}} + 2\sqrt[n]{\frac{2}{c + a}}.$$

Trường hợp $n = 2$, ta có

$$\frac{1}{\sqrt{a}} + \frac{1}{\sqrt{b}} + \frac{1}{\sqrt{c}} + 3\sqrt{\frac{3}{a + b + c}} \ge 2\sqrt{\frac{2}{a + b}} + 2\sqrt{\frac{2}{b + c}} + 2\sqrt{\frac{2}{c + a}}.$$

- Hàm số $f(x) = |x|$ thỏa mãn tính chất $f\left(\dfrac{x + y}{2}\right) \le \dfrac{f(x) + f(y)}{2}$ nên nó cũng là một hàm lồi. Vì thế chúng ta có

$$|a| + |b| + |c| + |a + b + c| \ge |a + b| + |b + c| + |c + a|.$$

*Nhận xét 3.* Đây chính là một trường hợp riêng của bất đẳng thức Hlawka nổi tiếng.

- Xét hàm $f(x) = -\dfrac{x}{\sqrt{x^2 + 1}}$ có $f''(x) = \dfrac{3x}{(x^2 + 1)^2\sqrt{x^2 + 1}} > 0$ với mọi $x \in (0, +\infty)$. Như vậy $f$ là hàm lồi trên $(0, \infty)$. Do đó, theo bất đẳng thức Popoviciu thì với mọi số thực dương $a, b, c$ ta luôn có

$$\frac{a}{\sqrt{a^2 + 1}} + \frac{b}{\sqrt{b^2 + 1}} + \frac{c}{\sqrt{c^2 + 1}} + \frac{3(a + b + c)}{\sqrt{(a + b + c)^2 + 9}} \le \frac{2(a + b)}{\sqrt{(a + b)^2 + 4}} + \frac{2(b + c)}{\sqrt{(b + c)^2 + 4}} + \frac{2(c + a)}{\sqrt{(c + a)^2 + 4}}.$$

- Dễ dàng kiểm tra được rằng hàm số $f(x) = x\ln x$ lồi trên $(0, +\infty)$ nên với mọi $a, b, c > 0$ ta có

$$a\ln a + b\ln b + c\ln c + (a + b + c)\ln\frac{a + b + c}{3} \ge (a + b)\ln\frac{a + b}{2} + (b + c)\ln\frac{b + c}{2} + (c + a)\ln\frac{c + a}{2}$$

$$\Leftrightarrow a^a b^b c^c \left(\frac{a + b + c}{3}\right)^{a + b + c} \ge \left(\frac{a + b}{2}\right)^{a + b} \left(\frac{b + c}{2}\right)^{b + c} \left(\frac{c + a}{2}\right)^{c + a}$$

$$\Leftrightarrow \frac{a^a b^b c^c (a + b + c)^{a + b + c}}{(a + b)^{a + b}(b + c)^{b + c}(c + a)^{c + a}} \ge \left(\frac{3}{4}\right)^{a + b + c}.$$

- Hàm số $f(x) = \dfrac{1}{1 + e^x}$ lồi trên $[0, +\infty)$ vì $f''(x) = \dfrac{e^x(e^x - 1)}{(e^x + 1)^3} \ge 0$ với mọi $x \ge 0$. Do đó, theo bất đẳng thức Popoviciu, với mọi $x, y, z \ge 0$ ta có

$$\frac{1}{1 + e^x} + \frac{1}{1 + e^y} + \frac{1}{1 + e^z} + \frac{3}{1 + e^{\frac{x + y + z}{3}}} \ge \frac{2}{1 + e^{\frac{x + y}{2}}} + \frac{2}{1 + e^{\frac{y + z}{2}}} + \frac{2}{1 + e^{\frac{z + x}{2}}}.$$

Từ bất đẳng thức này, thay bộ $(x, y, z)$ bởi $(\ln a, \ln b, \ln c)$ với $a, b, c \ge 1$, ta được

$$\frac{1}{1 + a} + \frac{1}{1 + b} + \frac{1}{1 + c} + \frac{3}{1 + \sqrt[3]{abc}} \ge \frac{2}{1 + \sqrt{ab}} + \frac{2}{1 + \sqrt{bc}} + \frac{2}{1 + \sqrt{ca}}.$$

- Xét hàm $f(x) = -\sin x$ có $f''(x) = \sin x > 0$ với mọi $x \in (0, \pi)$ nên $f$ lồi trên $(0, \pi)$. Thế thì với mọi $x, y, z \in (0, \pi)$ ta có

$$\sin x + \sin y + \sin z + 3\sin\frac{x + y + z}{3} \le 2\sin\frac{x + y}{2} + 2\sin\frac{y + z}{2} + 2\sin\frac{z + x}{2}.$$

Thay $(x, y, z)$ bởi $(A, B, C)$ với $A, B, C$ là ba góc của một tam giác, ta thu được

$$\sin A + \sin B + \sin C + \frac{3\sqrt{3}}{2} \le 2\left(\cos\frac{A}{2} + \cos\frac{B}{2} + \cos\frac{C}{2}\right).$$

Hoàn toàn tương tự, chúng ta cũng xây dựng được

$$\cos A + \cos B + \cos C + \frac{3}{2} \le 2\left(\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2}\right)$$

trong đó $A, B, C$ là ba góc của tam giác nhọn $ABC$.

- Xét hàm $f(x) = \tan x$ có $f''(x) = \dfrac{2\sin x}{\cos^3 x} > 0$ với mọi $x \in \left(0, \dfrac{\pi}{2}\right)$. Nghĩa là $f$ lồi trên $\left(0, \dfrac{\pi}{2}\right)$. Từ đó suy ra:

$$\tan x + \tan y + \tan z + 3\tan\frac{x + y + z}{3} \ge 2\tan\frac{x + y}{2} + 2\tan\frac{y + z}{2} + 2\tan\frac{z + x}{2}$$

trong đó $x, y, z \in \left(0, \dfrac{\pi}{2}\right)$. Thay $(x, y, z)$ bởi $\left(\dfrac{A}{2}, \dfrac{B}{2}, \dfrac{C}{2}\right)$ với $A, B, C$ là ba góc của một tam giác, thì thu được

$$\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} + \sqrt{3} \ge 2\left(\tan\frac{A + B}{4} + \tan\frac{B + C}{4} + \tan\frac{C + A}{4}\right).$$

Tương tự như thế, đối với hàm $f(x) = \cot x$ chúng ta cũng có:

$$\cot x + \cot y + \cot z + 3\cot\frac{x + y + z}{3} \ge 2\cot\frac{x + y}{2} + 2\cot\frac{y + z}{2} + 2\cot\frac{z + x}{2}$$

với $x, y, z \in \left(0, \dfrac{\pi}{2}\right)$. Từ đây cũng suy ra được

$$\cot A + \cot B + \cot C + \sqrt{3} \ge 2\left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right)$$

ở đó $A, B, C$ là ba góc của một tam giác nhọn.

- Tương tự như trên, nhờ bất đẳng thức Popoviciu ta cũng xây dựng được cho hàm lồi (trên $[0, \infty)$) $f(x) = xe^x$ như sau:

$$ae^a + be^b + ce^c + (a + b + c)e^{\frac{a + b + c}{3}} \ge (a + b)e^{\frac{a + b}{2}} + (b + c)e^{\frac{b + c}{2}} + (c + a)e^{\frac{c + a}{2}}$$

ở đó $a, b, c \ge 0$. Từ đây ta lại thay thế $(a, b, c)$ bởi $(\ln x, \ln y, \ln z)$ với $x, y, z \ge 1$ thì thu được

$$x\ln x + y\ln y + z\ln z + \sqrt[3]{xyz}\ln(xyz) \ge \sqrt{xy}\ln(xy) + \sqrt{yz}\ln(yz) + \sqrt{zx}\ln(zx)$$

hay $x^x y^y z^z (xyz)^{\sqrt[3]{xyz}} \ge (xy)^{\sqrt{xy}}(yz)^{\sqrt{yz}}(zx)^{\sqrt{zx}}$.

## III. Xây dựng các bài toán từ bất đẳng thức Jensen

- Từ hai hàm số lồi $f(x) = x^n$ và $f(x) = \dfrac{1}{x^n}$, kết hợp với bất đẳng thức Jensen, chúng ta suy ra: với $a, b, c > 0$ thỏa mãn $a + b + c = 1$ thì với mọi $x, y, z > 0$ ta luôn có

$$ax^n + by^n + cz^n \ge (ax + by + cz)^n, \qquad \frac{a}{x^n} + \frac{b}{y^n} + \frac{c}{z^n} \ge \frac{1}{(ax + by + cz)^n}.$$

  - Chọn $x = a, y = b, z = c$ ta được

    $$a^{n+1} + b^{n+1} + c^{n+1} \ge (a^2 + b^2 + c^2)^n, \qquad \frac{1}{a^{n-1}} + \frac{1}{b^{n-1}} + \frac{1}{c^{n-1}} \ge \frac{1}{(a^2 + b^2 + c^2)^n}.$$

  - Chọn $x = b + c, y = c + a, z = a + b$ thì được

    $$\frac{a(b + c)^n + b(c + a)^n + c(a + b)^n}{(ab + bc + ca)^n} \ge 2^n, \qquad (ab + bc + ca)^n \left[\frac{a}{(b + c)^n} + \frac{b}{(c + a)^n} + \frac{c}{(a + b)^n}\right] \ge \frac{1}{2^n}.$$

  - Chọn $x = \dfrac{bc}{a}, y = \dfrac{ca}{b}, z = \dfrac{ab}{c}$ ta được

    $$a\left(\frac{bc}{a}\right)^n + b\left(\frac{ca}{b}\right)^n + c\left(\frac{ab}{c}\right)^n \ge (ab + bc + ca)^n, \qquad a\left(\frac{a}{bc}\right)^n + b\left(\frac{b}{ca}\right)^n + c\left(\frac{c}{ab}\right)^n \ge \frac{1}{(ab + bc + ca)^n}.$$

  - Chọn $x = \dfrac{b + c}{a}, y = \dfrac{c + a}{b}, z = \dfrac{a + b}{c}$ ta được

    $$a\left(\frac{b + c}{a}\right)^n + b\left(\frac{c + a}{b}\right)^n + c\left(\frac{a + b}{c}\right)^n \ge 2^n, \qquad a\left(\frac{a}{b + c}\right)^n + b\left(\frac{b}{c + a}\right)^n + c\left(\frac{c}{a + b}\right)^n \ge \frac{1}{2^n}.$$

- Tương tự như trên, sử dụng bất đẳng thức Jensen cho hai hàm số $f(x) = -\sqrt[n]{x}$ và $f(x) = \dfrac{1}{\sqrt[n]{x}}$ đều lồi trên $(0, +\infty)$, chúng ta có

$$a\sqrt[n]{x} + b\sqrt[n]{y} + c\sqrt[n]{z} \le \sqrt[n]{ax + by + cz}, \qquad \frac{a}{\sqrt[n]{x}} + \frac{b}{\sqrt[n]{y}} + \frac{c}{\sqrt[n]{z}} \ge \frac{1}{\sqrt[n]{ax + by + cz}},$$

trong đó $a, b, c, x, y, z > 0$ và $a + b + c = 1$. Từ đây, ta lại thay bộ $(x, y, z)$ lần lượt bởi $(a, b, c)$, $\left(\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}\right)$, $(b + c, c + a, a + b)$, $\left(\dfrac{bc}{a}, \dfrac{ca}{b}, \dfrac{ab}{c}\right)$, $\left(\dfrac{b + c}{a}, \dfrac{c + a}{b}, \dfrac{a + b}{c}\right)$ thì thu được:

$$\frac{1}{\sqrt[n]{3}} \le a\sqrt[n]{a} + b\sqrt[n]{b} + c\sqrt[n]{c} \le \sqrt[n]{a^2 + b^2 + c^2}, \qquad \sqrt[n]{3} \ge \frac{a}{\sqrt[n]{a}} + \frac{b}{\sqrt[n]{b}} + \frac{c}{\sqrt[n]{c}} \ge \frac{1}{\sqrt[n]{a^2 + b^2 + c^2}},$$

$$\frac{a\sqrt[n]{b + c} + b\sqrt[n]{c + a} + c\sqrt[n]{a + b}}{\sqrt[n]{ab + bc + ca}} \le \sqrt[n]{2}, \qquad \sqrt[n]{ab + bc + ca}\left(\frac{a}{\sqrt[n]{b + c}} + \frac{b}{\sqrt[n]{c + a}} + \frac{c}{\sqrt[n]{a + b}}\right) \ge \frac{1}{\sqrt[n]{2}},$$

$$a\sqrt[n]{\frac{bc}{a}} + b\sqrt[n]{\frac{ca}{b}} + c\sqrt[n]{\frac{ab}{c}} \le \sqrt[n]{ab + bc + ca}, \qquad a\sqrt[n]{\frac{a}{bc}} + b\sqrt[n]{\frac{b}{ca}} + c\sqrt[n]{\frac{c}{ab}} \ge \frac{1}{\sqrt[n]{ab + bc + ca}},$$

$$a\sqrt[n]{\frac{b + c}{a}} + b\sqrt[n]{\frac{c + a}{b}} + c\sqrt[n]{\frac{a + b}{c}} \le \sqrt[n]{2}, \qquad a\sqrt[n]{\frac{a}{b + c}} + b\sqrt[n]{\frac{b}{c + a}} + c\sqrt[n]{\frac{c}{a + b}} \ge \frac{1}{\sqrt[n]{2}}.$$

Mặt khác, nếu chọn $x = a^2 + 8bc, y = b^2 + 8ca, z = c^2 + 8ab$ thì hai bất đẳng thức trên trở thành

$$a\sqrt[n]{a^2 + 8bc} + b\sqrt[n]{b^2 + 8ca} + c\sqrt[n]{c^2 + 8ab} \le \sqrt[n]{a(a^2 + 8bc) + b(b^2 + 8ca) + c(c^2 + 8ab)}$$

$$= \sqrt[n]{a^3 + b^3 + c^3 + 24abc} \le \sqrt[n]{a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a)} = \sqrt[n]{(a + b + c)^3} = 1.$$

Đặc biệt, bài bất đẳng thức IMO năm 2001 là một trường hợp riêng của bài toán trên, khi $n = 2$:

$$a\sqrt{a^2 + 8bc} + b\sqrt{b^2 + 8ca} + c\sqrt{c^2 + 8ab} \le (a + b + c)^2, \qquad \frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}} \ge 1.$$

- Khi $abc = 1$ chúng ta có đồng nhất thức: $\dfrac{1}{1 + a + ab} + \dfrac{1}{1 + b + bc} + \dfrac{1}{1 + c + ca} = 1$. Do đó với $f$ là một hàm số lồi và $a, b, c, x, y, z > 0$ chúng ta có:

$$\frac{f(x)}{1 + a + ab} + \frac{f(y)}{1 + b + bc} + \frac{f(z)}{1 + c + ca} \ge f\left(\frac{x}{1 + a + ab} + \frac{y}{1 + b + bc} + \frac{z}{1 + c + ca}\right).$$

Chọn $f$ là những hàm ở trên thì được

$$\frac{x^n}{1 + a + ab} + \frac{y^n}{1 + b + bc} + \frac{z^n}{1 + c + ca} \ge \left(\frac{x}{1 + a + ab} + \frac{y}{1 + b + bc} + \frac{z}{1 + c + ca}\right)^n,$$

$$\text{và} \quad \frac{\sqrt[n]{x}}{1 + a + ab} + \frac{\sqrt[n]{y}}{1 + b + bc} + \frac{\sqrt[n]{z}}{1 + c + ca} \le \sqrt[n]{\frac{x}{1 + a + ab} + \frac{y}{1 + b + bc} + \frac{z}{1 + c + ca}}.$$

Từ đây ta lại tiếp tục lấy $(x, y, z) = (a, b, c)$ để thu được:

$$\frac{a^n}{1 + a + ab} + \frac{b^n}{1 + b + bc} + \frac{c^n}{1 + c + ca} \ge 1 \quad \text{và} \quad \frac{\sqrt[n]{a}}{1 + a + ab} + \frac{\sqrt[n]{b}}{1 + b + bc} + \frac{\sqrt[n]{c}}{1 + c + ca} \le 1.$$

- Sử dụng bất đẳng thức Jensen với hàm lồi $f(x) = x\ln x$ ta cũng có

$$ax\ln x + by\ln y + cz\ln z \ge (ax + by + cz)\ln(ax + by + cz),$$

ở đó $a, b, c, x, y, z > 0$ và $a + b + c = 1$. Hay có thể viết dưới dạng: $x^{ax} \cdot y^{by} \cdot z^{cz} \ge (ax + by + cz)^{ax + by + cz}$. Lại thay bộ $(x, y, z)$ lần lượt bởi $(a, b, c)$, $(b + c, c + a, a + b)$, $\left(\dfrac{bc}{a}, \dfrac{ca}{b}, \dfrac{ab}{c}\right)$, $\left(\dfrac{b + c}{a}, \dfrac{c + a}{b}, \dfrac{a + b}{c}\right)$ thì được:

$$a^{a^2} b^{b^2} c^{c^2} \ge (a^2 + b^2 + c^2)^{a^2 + b^2 + c^2}, \qquad (b + c)^{a(b + c)} \cdot (c + a)^{b(c + a)} \cdot (a + b)^{c(a + b)} \ge (2ab + 2bc + 2ca)^{2ab + 2bc + 2ca},$$

$$\left(\frac{bc}{a}\right)^{bc} \cdot \left(\frac{ca}{b}\right)^{ca} \cdot \left(\frac{ab}{c}\right)^{ab} \ge (ab + bc + ca)^{ab + bc + ca}, \qquad \left(\frac{b + c}{a}\right)^{b + c} \cdot \left(\frac{c + a}{b}\right)^{c + a} \cdot \left(\frac{a + b}{c}\right)^{a + b} \ge 4.$$

- Áp dụng bất đẳng thức Jensen cho hàm lõm $f(x) = \ln x$, ta được

$$\alpha_1 \ln x_1 + \alpha_2 \ln x_2 + \cdots + \alpha_n \ln x_n \le \ln(\alpha_1 x_1 + \alpha_2 x_2 + \cdots + \alpha_n x_n) \Leftrightarrow x_1^{\alpha_1} x_2^{\alpha_2} \cdots x_n^{\alpha_n} \le \alpha_1 x_1 + \alpha_2 x_2 + \cdots + \alpha_n x_n,$$

trong đó $\alpha_i > 0, x_i > 0$ và $\alpha_1 + \alpha_2 + \cdots + \alpha_n = 1$.

*Nhận xét 4.* Đây chính là bất đẳng thức AM-GM suy rộng (weighted AM-GM inequality) mà chúng ta đã biết. Ngoài ra nó cũng có thể được xây dựng từ hàm lồi $f(x) = e^x$.

Trường hợp $n = 3$, chúng ta có (với $a, b, c, x, y, z > 0$ và $a + b + c = 1$): $ax + by + cz \ge x^a y^b z^c$.  
Lần lượt thay $(x, y, z)$ bởi $(a, b, c)$, $\left(\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}\right)$, $(b, c, a)$, $(c, a, b)$, $(b + c, c + a, a + b)$, $\left(\dfrac{bc}{a}, \dfrac{ca}{b}, \dfrac{ab}{c}\right)$, $\left(\dfrac{b + c}{a}, \dfrac{c + a}{b}, \dfrac{a + b}{c}\right)$ thì thu được:

$$a^2 + b^2 + c^2 \ge a^a b^b c^c \ge \frac{1}{3} \ge \max\{b^a c^b a^c,\; a^b b^c c^a\}, \qquad 2(ab + bc + ca) \ge (b + c)^a (c + a)^b (a + b)^c,$$

$$\left(\frac{bc}{a}\right)^a \cdot \left(\frac{ca}{b}\right)^b \cdot \left(\frac{ab}{c}\right)^c \le ab + bc + ca, \qquad \left(\frac{b + c}{a}\right)^a \cdot \left(\frac{c + a}{b}\right)^b \cdot \left(\frac{a + b}{c}\right)^c \le 2.$$

Từ dãy bất đẳng thức đầu tiên có thể suy ra $\min\{a^{a - b} b^{b - c} c^{c - a},\; a^{a - c} b^{b - a} c^{c - b}\} \ge 1$. Sử dụng bất đẳng thức AM-GM suy rộng chúng ta dễ dàng xây dựng được bài toán:

$$a^a b^b c^c + a^b b^c c^a + a^c b^a c^b \le (a + b + c)^2 = 1.$$

- Theo phần trên, hàm số $f(x) = -\dfrac{x}{\sqrt{x^2 + 1}}$ cũng lồi trên $(0, +\infty)$ nên với mọi $a, b, c, x, y, z > 0$ và $a + b + c = 1$, ta có

$$\frac{ax}{\sqrt{x^2 + 1}} + \frac{by}{\sqrt{y^2 + 1}} + \frac{cz}{\sqrt{z^2 + 1}} \le \frac{ax + by + cz}{\sqrt{(ax + by + cz)^2 + 1}}.$$

Nếu ta chọn $a = b = c = 1/3$ thì được $\dfrac{x}{\sqrt{x^2 + 1}} + \dfrac{y}{\sqrt{y^2 + 1}} + \dfrac{z}{\sqrt{z^2 + 1}} \le \dfrac{3(x + y + z)}{\sqrt{(x + y + z)^2 + 9}}$.  
Còn nếu ta lại thay $(x, y, z)$ lần lượt bởi $(a, b, c)$, $\left(\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}\right)$, $\left(\dfrac{1}{\sqrt{a}}, \dfrac{1}{\sqrt{b}}, \dfrac{1}{\sqrt{c}}\right)$, $(bc, ca, ab)$, $\left(\dfrac{bc}{a}, \dfrac{ca}{b}, \dfrac{ab}{c}\right)$, $(b + c, c + a, a + b)$, $\left(\dfrac{b + c}{a}, \dfrac{c + a}{b}, \dfrac{a + b}{c}\right)$ thì thu được:

$$\frac{a^2}{\sqrt{a^2 + 1}} + \frac{b^2}{\sqrt{b^2 + 1}} + \frac{c^2}{\sqrt{c^2 + 1}} \le \frac{a^2 + b^2 + c^2}{\sqrt{(a^2 + b^2 + c^2)^2 + 1}}, \qquad \frac{a}{\sqrt{a^2 + 1}} + \frac{b}{\sqrt{b^2 + 1}} + \frac{c}{\sqrt{c^2 + 1}} \le \frac{3}{\sqrt{10}},$$

$$\frac{a}{\sqrt{a + 1}} + \frac{b}{\sqrt{b + 1}} + \frac{c}{\sqrt{c + 1}} \le \frac{\sqrt{a} + \sqrt{b} + \sqrt{c}}{\sqrt{2(\sqrt{ab} + \sqrt{bc} + \sqrt{ca} + 1)}}, \qquad \frac{1}{\sqrt{b^2 c^2 + 1}} + \frac{1}{\sqrt{c^2 a^2 + 1}} + \frac{1}{\sqrt{a^2 b^2 + 1}} \le \frac{3}{\sqrt{9a^2 b^2 c^2 + 1}},$$

$$\frac{1}{\sqrt{b^2 c^2 + a^2}} + \frac{1}{\sqrt{c^2 a^2 + b^2}} + \frac{1}{\sqrt{a^2 b^2 + c^2}} \le \frac{\frac{1}{a} + \frac{1}{b} + \frac{1}{c}}{\sqrt{(ab + bc + ca)^2 + 1}},$$

$$\frac{a(b + c)}{\sqrt{(b + c)^2 + 1}} + \frac{b(c + a)}{\sqrt{(c + a)^2 + 1}} + \frac{c(a + b)}{\sqrt{(a + b)^2 + 1}} \le \frac{2(ab + bc + ca)}{\sqrt{4(ab + bc + ca)^2 + 1}},$$

$$\frac{a(b + c)}{\sqrt{a^2 + (b + c)^2}} + \frac{b(c + a)}{\sqrt{b^2 + (c + a)^2}} + \frac{c(a + b)}{\sqrt{c^2 + (a + b)^2}} \le \frac{2}{\sqrt{5}}.$$

Trong bất đẳng thức trên, khi chúng ta thay bộ $(x, y, z)$ bởi $\left(\dfrac{x}{a}, \dfrac{y}{b}, \dfrac{z}{c}\right)$ thì nhận được kết quả

$$\frac{ax}{\sqrt{a^2 + x^2}} + \frac{by}{\sqrt{b^2 + y^2}} + \frac{cz}{\sqrt{c^2 + z^2}} \le \frac{x + y + z}{\sqrt{(x + y + z)^2 + 1}}.$$

Chọn $x = 1, y = 2, z = 3$ ta có một hệ quả trực tiếp là $\dfrac{a}{\sqrt{a^2 + 1}} + \dfrac{2b}{\sqrt{b^2 + 4}} + \dfrac{3c}{\sqrt{c^2 + 9}} \le \dfrac{6}{\sqrt{37}}$.  
Hay có thể chọn $a = \dfrac{1}{2}, b = \dfrac{1}{3}, c = \dfrac{1}{6}$ ($a + b + c = 1$) thì thu được

$$\frac{x}{\sqrt{1 + 4x^2}} + \frac{y}{\sqrt{1 + 9y^2}} + \frac{z}{\sqrt{1 + 36z^2}} \le \frac{x + y + z}{\sqrt{(x + y + z)^2 + 1}}.$$

- Sử dụng bất đẳng thức Jensen cho hàm lõm $f(x) = \ln x$ với $a, b, c > 0$ ta có

$$\frac{a}{a + b + c}\ln a + \frac{b}{a + b + c}\ln b + \frac{c}{a + b + c}\ln c \le \ln\left(\frac{a^2 + b^2 + c^2}{a + b + c}\right) \Leftrightarrow a^a b^b c^c \le \left(\frac{a^2 + b^2 + c^2}{a + b + c}\right)^{a + b + c}.$$

Từ đây, cho thêm điều kiện $a^2 + b^2 + c^2 = 1$ thì thu được $a^a b^b c^c (a + b + c)^{a + b + c} \le 1$. Còn nếu cho điều kiện $a + b + c = 1$ thì lại được $a^a b^b c^c \le a^2 + b^2 + c^2$.

- Tương tự nhờ bất đẳng thức Jensen và hàm $f(x) = xe^x$ lồi trên $(0, +\infty)$ ta xây dựng được

$$axe^x + bye^y + cze^z \ge (ax + by + cz)e^{ax + by + cz}$$

ở đó $a, b, c, x, y, z \ge 0$ và $a + b + c = 1$. Ta cũng sẽ tiến hành thay $(x, y, z)$ bởi $(\ln u, \ln v, \ln w)$ với $u, v, w \ge 1$ để thu được: $u^{au} v^{bv} w^{cw} \ge (u^a v^b w^c)^{u^a v^b w^c}$. Chọn $a = b = c = \dfrac{1}{3}$ thì $\sqrt[3]{u^u v^v w^w} \ge (\sqrt[3]{uvw})^{\sqrt[3]{uvw}}$. Chọn $(u, v, w) = \left(\dfrac{1}{a}, \dfrac{1}{b}, \dfrac{1}{c}\right)$ thì $(a^a b^b c^c)^{a^{-a} b^{-b} c^{-c}} \ge abc$.

- Cũng sử dụng bất đẳng thức Jensen cho hàm $f(x) = \dfrac{1}{1 + e^x}$ lồi trên $[0, +\infty)$, với $a_i > 0$ và $a_1 + a_2 + \cdots + a_n = 1$, chúng ta có

$$\frac{a_1}{1 + e^{x_1}} + \frac{a_2}{1 + e^{x_2}} + \cdots + \frac{a_n}{1 + e^{x_n}} \ge \frac{1}{1 + e^{a_1 x_1 + a_2 x_2 + \cdots + a_n x_n}}.$$

Thay $(x_1, x_2, \ldots, x_n)$ bởi $(\ln x_1, \ln x_2, \ldots, \ln x_n)$ với điều kiện $x_i \ge 1$, ta được

$$\frac{a_1}{1 + x_1} + \frac{a_2}{1 + x_2} + \cdots + \frac{a_n}{1 + x_n} \ge \frac{1}{1 + x_1^{a_1} x_2^{a_2} \cdots x_n^{a_n}}.$$

Nếu chọn $a_1 = a_2 = \cdots = a_n = \dfrac{1}{n}$ thì thu được

$$\frac{1}{1 + x_1} + \frac{1}{1 + x_2} + \cdots + \frac{1}{1 + x_n} \ge \frac{n}{1 + \sqrt[n]{x_1 x_2 \cdots x_n}},$$

đây chính là một bài toán trong IMO Shortlist 1998 (do Australia đề nghị). Xét riêng trường hợp $n = 3$ và chọn $a_1 = \dfrac{1}{2}, a_2 = \dfrac{1}{3}, a_3 = \dfrac{1}{6}$, ta có

$$\frac{3}{1 + a^2} + \frac{2}{1 + b^3} + \frac{1}{1 + c^6} \ge \frac{6}{1 + abc},$$

ở đó $a, b, c \ge 1$. Đây cũng là một bài toán rất quen thuộc.

- Ta tiếp tục chọn hàm $f(x) = \ln(1 + e^x)$. Dễ dàng kiểm tra được $f$ là hàm lồi. Do đó (theo bất đẳng thức Jensen) với $a_i > 0$ và $a_1 + a_2 + \cdots + a_n = 1$, ta có

$$a_1 \ln(1 + e^{x_1}) + \cdots + a_n \ln(1 + e^{x_n}) \ge \ln\left(1 + e^{a_1 x_1 + \cdots + a_n x_n}\right)$$

hay $(1 + e^{x_1})^{a_1} \cdots (1 + e^{x_n})^{a_n} \ge 1 + e^{a_1 x_1 + \cdots + a_n x_n}$. Ta lại tiến hành thay $(x_1, x_2, \ldots, x_n)$ bởi $(\ln x_1, \ln x_2, \ldots, \ln x_n)$ trong đó $x_i > 0$ thì thu được

$$(1 + x_1)^{a_1} \cdots (1 + x_n)^{a_n} \ge 1 + x_1^{a_1} \cdots x_n^{a_n}.$$

Nếu lấy $a_1 = a_2 = \cdots = a_n = \dfrac{1}{n}$ thì $\sqrt[n]{(1 + x_1)(1 + x_2) \cdots (1 + x_n)} \ge 1 + \sqrt[n]{x_1 x_2 \cdots x_n}$. Đây chính là một hệ quả quen thuộc của bất đẳng thức Holder. Xét riêng trường hợp $n = 3$, và với $x, y, z > 0$; $a, b, c > 0$; $a + b + c = 1$ ta có $(1 + x)^a (1 + y)^b (1 + z)^c \ge 1 + x^a y^b z^c$. Đặc biệt hóa bất đẳng thức này bằng cách chọn $a = \dfrac{1}{2}, b = \dfrac{1}{3}, c = \dfrac{1}{6}$ thì

$$\sqrt{1 + x}\sqrt[3]{1 + y}\sqrt[6]{1 + z} \ge 1 + \sqrt{x}\sqrt[3]{y}\sqrt[6]{z}.$$

Lặp lại quá trình trên đối với các hàm lồi $f(x) = \sqrt{1 + e^x}$ và $f(x) = \ln\left(1 + \dfrac{1}{x}\right)$, chúng ta cũng thu được một số kết quả hay (việc tìm các kết quả này dành cho bạn đọc).

## Bài tập luyện tập

Để kết thúc bài viết chúng tôi xin mời bạn đọc luyện tập một số bài toán nhẹ nhàng dưới đây:

**Bài 1 (Belarus, 1995).** Cho $0 < a, b < 1$ và $p, q \ge 0$ thỏa mãn $p + q = 1$. Chứng minh rằng $a^p b^q + (1 - a)^p (1 - b)^q \le 1$.

**Bài 2.** Cho $a_1, a_2, \ldots, a_n$ là các số thực không âm có tổng bằng $1$. Chứng minh rằng

$$a_1^{a_1} a_2^{a_2} \cdots a_n^{a_n} + a_1^{a_2} a_2^{a_3} \cdots a_n^{a_1} + \cdots + a_1^{a_n} a_2^{a_1} \cdots a_n^{a_{n-1}} \le 1.$$

**Bài 3.** Cho tam giác $ABC$ có chu vi bằng $1$. Chứng minh rằng

$$\frac{r}{a^2 + b^2 + c^2} \le (h_a)^a (h_b)^b (h_c)^c \le 3r.$$

**Bài 4.** Cho $a, b, c$ là các số thực dương thỏa mãn $a + b + c = 1$. Chứng minh rằng

$$a^{-a} b^{-b} c^{-c} + a^{-b} b^{-c} c^{-a} + a^{-c} b^{-a} c^{-b} \le a^{-1} + b^{-1} + c^{-1}.$$

**Bài 5.** Cho hai số thực dương $a, b$ có tổng bằng $1$. Chứng minh rằng $a^b b^a \le \dfrac{1}{2} \le a^a b^b$.
