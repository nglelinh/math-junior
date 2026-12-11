---
layout: thtt_article
title: "Một số ứng dụng của đa thức"
slug: "02-mot-so-ung-dung-cua-da-thuc"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Sơn Hà (GV PTCTT ĐHSP Hà Nội)"
issue: 335
month: "05"
year: 2005
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/335/02-mot-so-ung-dung-cua-da-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Chúng ta đã quen với việc tìm nghiệm của đa thức và chứng minh tính chất các nghiệm của đa thức. Bài viết này muốn giới thiệu ứng dụng việc lập đa thức nhận các số cho trước là nghiệm. Như vậy việc xét tính chất của các số cho trước đưa về việc xét tính chất nghiệm của đa thức.

### Một số kiến thức cơ bản về đa thức

1. Cho đa thức $f(x)$ thì $a$ là nghiệm của $f(x) \Leftrightarrow f(a) = 0 \Leftrightarrow f(x) \mathbin{\vdots} (x - a)$.
2. Ba số $a, b, c$ cho trước luôn là nghiệm của đa thức bậc ba:
$$f(x) = (x - a)(x - b)(x - c) = x^3 - (a+b+c)x^2 + (ab+bc+ca)x - abc.$$
3. Cho đa thức với hệ số nguyên
$$f(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0.$$
- Nếu đa thức có nghiệm hữu tỉ $\dfrac{p}{q}$ (với $(p,q)=1$) thì $p$ là ước của hệ số tự do $a_0$; $q$ là ước của hệ số bậc cao nhất $a_n$.
- Khi hệ số bậc cao nhất $a_n$ bằng $\pm 1$; nếu đa thức có nghiệm hữu tỉ thì mọi nghiệm hữu tỉ là nghiệm nguyên và là ước của hệ số tự do $a_0$. Nếu đa thức không có nghiệm nguyên thì không có nghiệm hữu tỉ.

### Vận dụng tính chất đa thức vào giải toán

#### Bài toán 1
*Cho số $a = \sqrt{2} + \sqrt[3]{3}$.*
1. *Lập đa thức hệ số nguyên nhận $a = \sqrt{2} + \sqrt[3]{3}$ là nghiệm.*
2. *Chứng minh $a = \sqrt{2} + \sqrt[3]{3}$ là số vô tỉ.*
3. *Tính giá trị của biểu thức $f(a)$ trong đó*
$$f(x) = x^{2010} - 6x^{2008} - 6x^{2007} + 12x^{2006} - 36x^{2005} + x^{2004} + 2004.$$

**1) Phân tích.** *Ta biến đổi để làm mất các căn thức sẽ tìm được đa thức nhận $a$ là nghiệm.*

**Lời giải.**
$$a = \sqrt{2} + \sqrt[3]{3} \Rightarrow a - \sqrt{2} = \sqrt[3]{3}$$
$$\Rightarrow a^3 - 3a^2\sqrt{2} + 6a - 2\sqrt{2} = 3$$
$$\Rightarrow a^3 + 6a - 3 = (3a^2 + 2)\sqrt{2}$$
$$\Rightarrow a^6 + 36a^2 + 9 + 2a^3 \cdot 6a - 2a^3 \cdot 3 - 2 \cdot 6a \cdot 3 = 2(9a^4 + 12a^2 + 4)$$
$$\Rightarrow a^6 - 6a^4 - 6a^3 + 12a^2 - 36a + 1 = 0.$$
Suy ra $a$ là nghiệm của đa thức với hệ số nguyên $g(x) = x^6 - 6x^4 - 6x^3 + 12x^2 - 36x + 1$.

**2) Phân tích.** *Để chứng tỏ số $a$ là số vô tỉ ta có thể lập đa thức với hệ số nguyên nhận $a$ là nghiệm rồi chứng minh đa thức không có nghiệm hữu tỉ.*

**Lời giải.** Giả sử $a$ là số hữu tỉ thì đa thức $g(x)$ trên có nghiệm hữu tỉ $a$. Do $g(x)$ là đa thức hệ số nguyên với hệ số bậc cao nhất là $1 \Rightarrow a$ là nghiệm nguyên của $g(x)$ và là ước của hệ số tự do $\Rightarrow a \in \{1; -1\}$. Tuy nhiên $g(1) = -34 \ne 0$; $g(-1) = 50 \ne 0$, mâu thuẫn. Vậy $a$ là số vô tỉ.

**3) Phân tích.** *Để tính $f(a)$ với $f(x)$ là đa thức bậc cao ta lập đa thức $g(x)$ (bậc nhỏ nhất) nhận $a$ là nghiệm rồi thực hiện phép chia $f(x)$ cho $g(x)$ được $f(x) = q(x) \cdot g(x) + r(x)$. Vì $g(a) = 0$ nên $f(a) = q(a) \cdot g(a) + r(a) = r(a)$. Do bậc của $r(x)$ nhỏ hơn bậc của $g(x)$ nên việc tính toán trở nên đơn giản.*

**Lời giải.**
$$f(x) = x^{2010} - 6x^{2008} - 6x^{2007} + 12x^{2006} - 36x^{2005} + x^{2004} + 2004 = x^{2004} \cdot g(x) + 2004.$$
Do $g(a) = 0$ nên $f(a) = a^{2004} \cdot g(a) + 2004 = 2004$.

#### Bài toán 2
*Cho các số $a, b$ thỏa mãn $b > \dfrac{a^2}{4}$. Rút gọn biểu thức:*
$$A = \sqrt[3]{\frac{ab + \sqrt{a^2b^2 - \frac{4}{27}(a^2-b)^3}}{2}} + \sqrt[3]{\frac{ab - \sqrt{a^2b^2 - \frac{4}{27}(a^2-b)^3}}{2}}.$$

**Phân tích.** *Để rút gọn hay tính giá trị của biểu thức ta lập đa thức nhận biểu thức đó là nghiệm rồi tìm nghiệm của đa thức dưới dạng đơn giản. Sau đó chứng minh đa thức có nghiệm duy nhất hoặc chỉ có một nghiệm phù hợp với tính chất của biểu thức ban đầu.*

**Lời giải.** Đặt
$$u = \sqrt[3]{\frac{ab + \sqrt{a^2b^2 - \frac{4}{27}(a^2-b)^3}}{2}}, \quad v = \sqrt[3]{\frac{ab - \sqrt{a^2b^2 - \frac{4}{27}(a^2-b)^3}}{2}}.$$
Suy ra $A = u + v$; $u^3 + v^3 = ab$ và $u \cdot v = \dfrac{a^2 - b}{3}$.
$$\Rightarrow A^3 = (u+v)^3 = u^3 + v^3 + 3uv(u+v) = ab + (a^2 - b)A$$
$$\Rightarrow A^3 - (a^2 - b)A - ab = 0 \Rightarrow (A - a)(A^2 + aA + b) = 0.$$
Do $a^2 - 4b < 0$ nên $A^2 + aA + b \ne 0$. Suy ra $A - a = 0$. Vậy $A = a$.

#### Bài toán 3
*Giải hệ phương trình:*
$$\begin{cases} x + y + z = 6 \\ x^2 + y^2 + z^2 = 14 \\ x^3 + y^3 + z^3 = 36 \end{cases}$$

**Phân tích.** *Để giải một hệ phương trình ba ẩn mà các phương trình biểu thị các giá trị của đa thức đối xứng của ba ẩn đó ta có thể chỉ ra các ẩn đều là nghiệm của một đa thức bậc ba rồi tìm tất cả các nghiệm của đa thức đó.*

**Lời giải.** Ta có:
$$(x+y+z)^2 = x^2 + y^2 + z^2 + 2(xy + yz + zx)$$
$$\Rightarrow xy + yz + zx = \frac{(x+y+z)^2 - (x^2+y^2+z^2)}{2} = 11.$$
$$3xyz = x^3 + y^3 + z^3 - (x+y+z)(x^2+y^2+z^2 - xy - yz - zx) = 36 - 6(14 - 11) = 18 \Rightarrow xyz = 6.$$
Như vậy $x, y, z$ là nghiệm của đa thức
$$f(X) = X^3 - 6X^2 + 11X - 6 = (X - 1)(X - 2)(X - 3)$$
$\Rightarrow f(X)$ có ba nghiệm là $X_1 = 1$; $X_2 = 2$; $X_3 = 3$.
Hệ đã cho có 6 nghiệm: $(1; 2; 3)$, $(1; 3; 2)$, $(2; 1; 3)$, $(2; 3; 1)$, $(3; 1; 2)$, $(3; 2; 1)$.

#### Bài toán 4
*Cho các số dương $x, y, z$ thỏa mãn các điều kiện $x + y + z = \dfrac{1}{2}$, $xy + yz + zx = -2$, $xyz = \dfrac{-1}{2}$. Tính $x^5 + y^5 + z^5$.*

**Phân tích.** *Để tính giá trị của một biểu thức nhiều ẩn mà biết giá trị của các biểu thức đối xứng của các ẩn đó, ta có thể chỉ ra các ẩn là nghiệm của một đa thức rồi đưa về việc tính biểu thức nghiệm của đa thức đó.*

**Lời giải.** Theo định lí Vi-ét đảo thì $x, y, z$ là nghiệm của đa thức
$$f(X) = X^3 - \frac{1}{2}X^2 - 2X + \frac{1}{2}.$$
Đặt $S_n = x^n + y^n + z^n$. Do $x$ là nghiệm của $f(X)$ nên
$$x^3 - \frac{1}{2}x^2 - 2x + \frac{1}{2} = 0 \Rightarrow x^3 = \frac{1}{2}x^2 + 2x - \frac{1}{2}$$
$$\Rightarrow x^{n+3} = \frac{1}{2}x^{n+2} + 2x^{n+1} - \frac{1}{2}x^n \quad \text{với } \forall n \in \mathbb{N}.$$
Chứng minh tương tự với $y, z$ ta có:
$$y^{n+3} = \frac{1}{2}y^{n+2} + 2y^{n+1} - \frac{1}{2}y^n, \qquad z^{n+3} = \frac{1}{2}z^{n+2} + 2z^{n+1} - \frac{1}{2}z^n \quad \text{với } \forall n \in \mathbb{N}.$$
Vậy $S_{n+3} = \dfrac{1}{2}S_{n+2} + 2S_{n+1} - \dfrac{1}{2}S_n$ với $\forall n \in \mathbb{N}$.

Ta có $S_0 = 3$; $S_1 = \dfrac{1}{2}$;
$$S_2 = (x+y+z)^2 - 2(xy+yz+zx) = \frac{17}{4}$$
$$\Rightarrow S_3 = \frac{1}{2}S_2 + 2S_1 - \frac{1}{2}S_0 = \frac{1}{2}\cdot\frac{17}{4} + 2\cdot\frac{1}{2} - \frac{1}{2}\cdot 3 = \frac{13}{8}$$
$$\Rightarrow S_4 = \frac{1}{2}S_3 + 2S_2 - \frac{1}{2}S_1 = \frac{1}{2}\cdot\frac{13}{8} + 2\cdot\frac{17}{4} - \frac{1}{2}\cdot\frac{1}{2} = \frac{145}{16}$$
$$\Rightarrow S_5 = \frac{1}{2}S_4 + 2S_3 - \frac{1}{2}S_2 = \frac{1}{2}\cdot\frac{145}{16} + 2\cdot\frac{13}{8} - \frac{1}{2}\cdot\frac{17}{4} = \frac{181}{32}.$$
Vậy $x^5 + y^5 + z^5 = \dfrac{181}{32}$.

Với phương pháp trên bạn đọc có thể tìm ra rất nhiều ứng dụng khác nữa của đa thức. Dưới đây là một số bài tập tự luyện ứng dụng tính chất của đa thức.

### Bài tập

**Bài 1.** Rút gọn biểu thức:
$$A = \sqrt[3]{a^3 + a + \frac{1}{3}\sqrt{27a^4 + 6a^2 + \frac{1}{3}}} + \sqrt[3]{a^3 + a - \frac{1}{3}\sqrt{27a^4 + 6a^2 + \frac{1}{3}}}.$$

**Bài 2.** Cho số $a = \sqrt[3]{2} - \sqrt[3]{4}$.
1. Lập đa thức hệ số nguyên nhận $a = \sqrt[3]{2} - \sqrt[3]{4}$ là nghiệm.
2. Chứng minh $a = \sqrt[3]{2} - \sqrt[3]{4}$ là một số vô tỉ.
3. Tính giá trị của biểu thức $f(a)$ trong đó $f(x) = x^5 + 2x^2 - 36x + 1992$.

**Bài 3.** Cho $x + y + z = 0$. Chứng minh các đẳng thức sau:
1. $\dfrac{x^3+y^3+z^3}{3} \cdot \dfrac{x^2+y^2+z^2}{2} = \dfrac{x^5+y^5+z^5}{5}$.
2. $\dfrac{x^7+y^7+z^7}{7} = \dfrac{x^5+y^5+z^5}{5} \cdot \dfrac{x^2+y^2+z^2}{2} = 2 \cdot \dfrac{x^3+y^3+z^3}{3} \cdot \dfrac{x^4+y^4+z^4}{4}$.

*(Gợi ý: Đặt $xy + yz + zx = a$; $xyz = b$, đã có $x + y + z = 0$ ta có thể biểu diễn hai vế cùng bằng một biểu thức của $a$ và $b$.)*

**Bài 4.** Tìm các số $x, y, z$ thỏa mãn các điều kiện:
$$x + y + z = \frac{7}{4}, \quad xy + yz + zx = \frac{7}{8}, \quad \frac{1}{x} + \frac{1}{y} + \frac{1}{z} = 7.$$
*(Lưu ý: trên bản in gốc, phân thức thứ ba của phương trình cuối in nhầm là $\frac{1}{x}$.)*
