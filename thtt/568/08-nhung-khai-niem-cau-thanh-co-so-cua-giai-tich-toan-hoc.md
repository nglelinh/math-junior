---
layout: thtt_article
title: "Những khái niệm cấu thành cơ sở của giải tích toán học"
slug: "nhung-khai-niem-cau-thanh-co-so-cua-giai-tich-toan-hoc"
section: "Lịch sử toán học"
author: "Nguyễn Thủy Thanh (Trường ĐHKHTN, ĐHQG Hà Nội)"
issue: 568
month: 10
year: 2024
magazine_pages: "28–34"
pages: "28–34"
lang: vi
permalink: /thtt/568/nhung-khai-niem-cau-thanh-co-so-cua-giai-tich-toan-hoc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/sec-lich-su.webp' | relative_url }}" alt="Chuyên mục Lịch sử toán học">
</figure>

Lịch sử phát triển của Giải tích toán học nói riêng và của Toán học nói chung chứng tỏ rằng loại đại lượng biến thiên đơn giản và quan trọng nhất mà dựa vào đó có thể nghiên cứu các loại đại lượng khác có tính chất biến thiên phức tạp hơn nhiều, là *đại lượng vô cùng bé* (ĐLVCB). Bên cạnh đó, người ta nghiên cứu các đại lượng có kiểu biến thiên ngược lại với các vô cùng bé (VCB) là *đại lượng vô cùng lớn* (ĐLVCL).

## I. Khái niệm vô hạn trong giải tích toán học

### 1. Khái niệm vô hạn
Khái niệm vô hạn ($\equiv$ vô cùng, vô cực, vô tận, ...) xuất hiện khắp mọi nơi trong toán học; như Hermann Weyl từng viết (1930): *"Toán học là môn khoa học của vô hạn"*. Học trò của Thales là **Anaximander** (khoảng 610–546 tr.CN) là nhà toán học và triết học Cổ Hy Lạp đầu tiên nghiên cứu về vô hạn với tác phẩm *"Apeiron"* (nghĩa là "vô tận", "vô hạn").

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/anaximander.webp' | relative_url }}" alt="Anaximander (khoảng 610–546 tr.CN)">
  <figcaption>Anaximander (khoảng 610–546 tr.CN).</figcaption>
</figure>

Ngay từ thời Aristoteles, các nhà bác học Cổ Hy Lạp đã phân biệt rõ hai kiểu vô hạn:
- **Vô hạn hiện thực (thực tế):** các phần tử của tập hợp tồn tại đồng thời cùng một lúc (chẳng hạn tập $\mathbb{N}$, tập $\mathbb{R}$, hay tập vô hạn điểm của một hình hình học).
- **Vô hạn tiềm năng:** các phần tử không tồn tại cùng lúc mà hình thành trong quá trình xây dựng liên tiếp (như chuyển từ $n$ sang $n + 1$, hay biểu diễn số thực dưới dạng phân số thập phân vô hạn).

Trong chuyên luận *"Bàn về tự nhiên"*, **Anaxagoras** (500–428 tr.CN) nhận xét: *"Giữa những cái nhỏ bé không tồn tại cái bé nhất nhưng bao giờ cũng có cái bé hơn"* và *"Cái lớn bao giờ cũng có cái lớn hơn nó..."*. Do đó, các nhà lịch sử toán học coi Anaxagoras là người đầu tiên đưa khái niệm vô cùng bé (VCB) và vô cùng lớn (VCL) tiềm năng vào toán học.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/anaxagoras.webp' | relative_url }}" alt="Anaxagoras (500–428 tr.CN)">
  <figcaption>Anaxagoras (500–428 tr.CN).</figcaption>
</figure>

### 2. Nguồn gốc ký hiệu vô hạn $\infty$
Ký hiệu vô hạn $\infty$ (lemniscate nằm ngang) được nhà toán học Anh **John Wallis** (1616–1703) sử dụng lần đầu năm 1655 trong tác phẩm *"Về các thiết diện conic"* (Latinh: *De sectionibus conisis*).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/john-wallis.webp' | relative_url }}" alt="John Wallis (1616–1703)">
  <figcaption>John Wallis (1616–1703).</figcaption>
</figure>

Biểu tượng này thường được liên hệ với hình ảnh cổ xưa *ouroboros* (tiếng Hy Lạp: *oura* = đuôi, *boros* = cắn) — con rắn cuộn vòng tự cắn đuôi mình tạo thành dáng số 8 nằm ngang.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/568/photos/ouroboros.webp' | relative_url }}" alt="Biểu tượng Ouroboros và ký hiệu vô hạn">
  <figcaption>Biểu tượng Ouroboros gắn với nguyên mẫu ký hiệu vô hạn $\infty$.</figcaption>
</figure>

Trong hình học xạ ảnh, trên đường thẳng có "một điểm xa vô tận" gắn với $\infty$. Trong Giải tích toán học, hệ thống số thực được mở rộng thêm hai phần tử $(-\infty)$ và $(+\infty)$ sao cho $-\infty < x < +\infty$ với mọi $x \in \mathbb{R}$.

## II. Đại lượng vô cùng bé

### 1. Dãy vô cùng bé (DVCB)
Dãy $(x_n)$ được gọi là **dãy vô cùng bé** nếu với mọi số thực dương $\varepsilon > 0$ tùy ý đều tồn tại $N = N(\varepsilon) > 0$ sao cho với mọi $n > N$ ta có $|x_n| < \varepsilon$:
$$\forall \varepsilon > 0,\; \exists N = N(\varepsilon) > 0,\; \forall n > N \Rightarrow |x_n| < \varepsilon \quad (2.1).$$
Nói cách khác, DVCB là dãy có giới hạn bằng $0$.

**Thí dụ 1.** *Chứng minh $x_n = \dfrac{1}{n + 1}$ là dãy vô cùng bé.*
**Lời giải.** Với $\varepsilon > 0$ tùy ý, xét $\dfrac{1}{n + 1} < \varepsilon \Leftrightarrow n > \dfrac{1}{\varepsilon} - 1$. Chọn $N(\varepsilon) = \left[\dfrac{1}{\varepsilon} - 1\right]$. Khi $n > N(\varepsilon)$ ta có $n \ge \left[\dfrac{1}{\varepsilon} - 1\right] + 1 > \dfrac{1}{\varepsilon} - 1$, do đó $|x_n| = \dfrac{1}{n + 1} < \varepsilon$.

**Thí dụ 2.** *Chứng minh $x_n = \dfrac{1}{5\sqrt{n} + 2}$ là dãy vô cùng bé.*
**Lời giải.** Xét $\dfrac{1}{5\sqrt{n} + 2} < \varepsilon \Leftrightarrow 5\sqrt{n} + 2 > \dfrac{1}{\varepsilon} \Rightarrow \sqrt{n} > \dfrac{1 - 2\varepsilon}{5\varepsilon} \Rightarrow n > \left(\dfrac{1 - 2\varepsilon}{5\varepsilon}\right)^2$. Chọn $N = \left[\left(\dfrac{1 - 2\varepsilon}{5\varepsilon}\right)^2\right]$, thì với mọi $n > N$ ta có $|x_n| < \varepsilon$.

**Thí dụ 3.** *Chứng minh $x_n = \dfrac{n}{a^n}$ ($a > 1$) là dãy vô cùng bé.*
**Lời giải.** Theo nhị thức Newton:
$$a^n = (1 + (a - 1))^n = 1 + n(a - 1) + \frac{n(n - 1)}{2}(a - 1)^2 + \dots > \frac{n(n - 1)}{2}(a - 1)^2.$$
Suy ra $|x_n| = \dfrac{n}{a^n} < \dfrac{2}{(n - 1)(a - 1)^2}$. Xét $\dfrac{2}{(n - 1)(a - 1)^2} < \varepsilon \Leftrightarrow n > \dfrac{2}{\varepsilon(a - 1)^2} + 1$. Chọn $N = \left[\dfrac{2}{\varepsilon(a - 1)^2} + 1\right]$, thì với mọi $n > N$ ta có $|x_n| < \varepsilon$.

### 2. Hàm vô cùng bé (HVCB)
Hàm $f(x)$ xác định trên khoảng $(a; b)$ (có thể trừ $x_0 \in (a; b)$) gọi là **hàm vô cùng bé** khi $x \to x_0$, ký hiệu $\lim_{x \to x_0} f(x) = 0$, nếu:
$$\forall \varepsilon > 0,\; \exists \delta = \delta(\varepsilon) > 0:\; \forall x\; (0 < |x - x_0| < \delta) \Rightarrow |f(x)| < \varepsilon \quad (2.2).$$
Tương tự cho $x \to x_0 + 0$, $x \to x_0 - 0$, và khi $x \to \infty$ ($\forall \varepsilon > 0, \exists \Delta > 0: |x| > \Delta \Rightarrow |f(x)| < \varepsilon$), $x \to -\infty$, $x \to +\infty$.

**Thí dụ 1.** *Chứng minh $f(x) = \dfrac{x + 2}{x + 3}$ là HVCB khi $x \to -2$.*
**Lời giải.** Nếu $0 < |x + 2| < \dfrac{1}{2}$ thì $|x + 3| > \dfrac{1}{2}$, nên $\left|\dfrac{x + 2}{x + 3}\right| < 2|x + 2|$. Chọn $\delta = \min\left\{\dfrac{1}{2};\, \dfrac{\varepsilon}{2}\right\}$, khi $0 < |x + 2| < \delta$ ta có $|f(x)| < \varepsilon$, vậy $\lim_{x \to -2} f(x) = 0$.

**Thí dụ 2.** *Chứng minh $f(x) = x^2 - 4$ là HVCB khi $x \to 2$.*
**Lời giải.** Khi $|x - 2| < 1$ thì $1 < x < 3 \Rightarrow x + 2 < 5$, nên $|x^2 - 4| = |x - 2||x + 2| < 5|x - 2|$. Chọn $\delta = \min\left\{1;\, \dfrac{\varepsilon}{5}\right\}$, ta có $|x^2 - 4| < \varepsilon$.

**Thí dụ 3.** *Chứng minh $f(x) = \dfrac{1}{x^2}$ là HVCB khi $x \to +\infty$.*
**Lời giải.** Với $\varepsilon > 0$, xét $\left|\dfrac{1}{x^2}\right| < \varepsilon \Leftrightarrow x > \sqrt{\dfrac{1}{\varepsilon} }$. Chọn $\Delta(\varepsilon) = \sqrt{\dfrac{1}{\varepsilon} }$, khi $x > \Delta$ ta có $|f(x)| < \varepsilon$.

## III. Đại lượng vô cùng lớn

### 1. Dãy vô cùng lớn (DVCL)
Dãy $(x_n)$ gọi là **dãy vô cùng lớn** khi $n \to \infty$, ký hiệu $\lim_{n \to \infty} x_n = \infty$, nếu:
$$\forall E > 0,\; \exists N = N(E):\; \forall n > N \Rightarrow |x_n| > E \quad (3.1).$$
*(Lưu ý: DVCL là dãy không hội tụ; ký hiệu $\lim x_n = \infty$ chỉ nghĩa là dãy vô cùng lớn chứ không phải dãy có giới hạn hữu hạn.)*

**Thí dụ 1.** *Chứng minh $x_n = \sqrt{n}$ là DVCL.*
**Lời giải.** Với $E > 0$ bất kỳ, chọn $N = [E^2] + 1 \ge E^2$. Với mọi $n \ge N$, $|x_n| = \sqrt{n} \ge \sqrt{E^2} = E$.

**Thí dụ 2.** *Chứng minh $x_n = q^n$ ($|q| > 1$) là DVCL.*
**Lời giải.** Với $E > 0$, xét $|q|^n > E \Leftrightarrow n > \log_{|q|} E$. Chọn $N = [\log_{|q|} E]$, khi $n > N$ ta có $|q|^n > E$.

**Thí dụ 3.** *Chứng minh dãy $x_n = 2^{n(-1)^n}$ là dãy không bị chặn nhưng không phải DVCL.*
**Lời giải.**
(i) Với $E > 0$ tùy ý, chọn $n$ chẵn thỏa mãn $n > \log_2 E$, khi đó $x_n = 2^n > E$, nên $(x_n)$ không bị chặn.
(ii) Khi $n$ lẻ, $x_n = 2^{-n} = \dfrac{1}{2^n} < 1$, nên có vô số số hạng nằm trong $(-1; 1)$. Do đó $(x_n)$ không phải DVCL.

*Kết luận:* Mọi DVCL đều không bị chặn, nhưng điều ngược lại không đúng.

### 2. Hàm vô cùng lớn (HVCL)
Hàm $f(x)$ xác định trên $(a; b)$ chứa $x_0$ gọi là **HVCL** khi $x \to x_0$, ký hiệu $\lim_{x \to x_0} f(x) = \infty$, nếu:
$$\forall E > 0,\; \exists \delta = \delta(E) > 0:\; \forall x\; (0 < |x - x_0| < \delta) \Rightarrow |f(x)| > E \quad (3.2).$$
Tương tự định nghĩa $\lim_{x \to x_0 \pm 0} f(x) = \infty$, $\lim_{x \to \pm\infty} f(x) = \pm\infty$ $(3.3)$.

**Thí dụ 1.** *Chứng minh $f(x) = \dfrac{1}{x - 2}$ là HVCL khi $x \to 2$.*
**Lời giải.** Với $E > 0$, $\left|\dfrac{1}{x - 2}\right| > E \Leftrightarrow |x - 2| < \dfrac{1}{E}$. Chọn $\delta = \dfrac{1}{E}$, khi $0 < |x - 2| < \delta$ ta có $|f(x)| > E$.

**Thí dụ 2.** *Hàm $y = x^3$ là HVCL khi $x \to \infty$.*
**Lời giải.** Chọn $\Delta = \sqrt[3]{E}$; khi $|x| > \sqrt[3]{E}$ thì $|x^3| > E$ ($x^3 \to +\infty$ khi $x \to +\infty$ và $x^3 \to -\infty$ khi $x \to -\infty$).

**Thí dụ 3.** *Chứng minh $\ln|x| \to -\infty$ khi $x \to 0$.*
**Lời giải.** Với $E > 0$, $\ln|x| < -E \Leftrightarrow 0 < |x| < e^{-E}$. Chọn $\delta = e^{-E} > 0$, khi $0 < |x| < \delta$ ta có $\ln|x| < -E$.

**Kết luận.** Các đại lượng vô cùng bé và vô cùng lớn hợp thành cơ sở vững chắc cho lý thuyết giới hạn và cho *Phép tính các vô cùng bé* — tên gọi lịch sử của Giải tích toán học ngày nay.

*Chú thích:* Lượng từ $\forall$ (chữ A lật ngược, từ *All* / *Alle*) do nhà toán học Đức **G. Gentzen** (1909–1945) đưa vào năm 1935; lượng từ $\exists$ (chữ E lật ngang, từ *Exist* / *Existieren*) do nhà toán học Ý **G. Peano** (1858–1932) đưa vào năm 1897.
