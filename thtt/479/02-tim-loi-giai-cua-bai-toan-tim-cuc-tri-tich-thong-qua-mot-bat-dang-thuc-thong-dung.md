---
layout: thtt_article
title: "Tìm lời giải của bài toán tìm cực trị tích thông qua một bất đẳng thức thông dụng"
slug: 02-tim-loi-giai-cua-bai-toan-tim-cuc-tri-tich-thong-qua-mot-bat-dang-thuc-thong-dung
section: "Dành cho Trung học cơ sở"
author: "Phạm Văn Sơn (GV Trường THCS Nguyễn Quang Bích, Tam Nông, Phú Thọ)"
issue: 479
month: "05"
year: 2017
magazine_pages: "1–3, tiếp tr. 28"
pages: [3, 4, 5, 30]
lang: vi
permalink: /thtt/479/02-tim-loi-giai-cua-bai-toan-tim-cuc-tri-tich-thong-qua-mot-bat-dang-thuc-thong-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Các bài toán cực trị chứa tích thường xuyên xuất hiện trong các kỳ thi đồng thời nó là dạng toán được rất nhiều bạn yêu toán quan tâm, tìm hiểu. Có nhiều cách để giải quyết dạng toán này. Xin giới thiệu tới bạn đọc một bất đẳng thức khá đơn giản sau giúp giải quyết hiệu quả các bài toán cực trị tích.

## I. Cơ sở lý thuyết

**Bất đẳng thức:**

$$x^m (b - x^n)^p \le \left(\frac{m}{n}\right)^{\frac{m}{n}} \cdot p^p \cdot \left(\frac{b}{\dfrac{m}{n} + p}\right)^{\frac{m}{n} + p} \qquad (*)$$

Dấu "$=$" xảy ra khi: $x = \sqrt[n]{\dfrac{mb}{m + pn}}$.

Với $b$ là số thực dương, $p, m, n \in \mathbb{N}^*$, $0 \le x \le \sqrt[n]{b}$ và ta công nhận công thức sau: $\sqrt[q]{a^p} = a^{\frac{p}{q}}$ với $p, q$ là các số nguyên dương, $a > 0$.

**Chứng minh.** Đặt $A = x^m (b - x^n)^p$.

Vì $0 \le x \le \sqrt[n]{b}$ nên $x \ge 0$, $b - x^n \ge 0 \Rightarrow A \ge 0$.

$$A = x^m (b - x^n)^p \Leftrightarrow A^n = \left(x^m (b - x^n)^p\right)^n = x^{mn}(b - x^n)^{pn} = (x^n)^m (b - x^n)^{pn}.$$

Đặt $x^n = a$, $0 \le a \le b \Rightarrow A^n = a^m (b - a)^{pn}$

$$= \underbrace{a \cdot a \cdot a \dots a}_{m} \underbrace{(b - a)(b - a)(b - a)\dots(b - a)}_{pn}$$

$$= \left(\frac{m}{pn}\right)^m \underbrace{\left(\frac{pn}{m}a\right)\left(\frac{pn}{m}a\right)\left(\frac{pn}{m}a\right)\dots\left(\frac{pn}{m}a\right)}_{m} \times \underbrace{(b - a)(b - a)(b - a)\dots(b - a)}_{pn}.$$

Áp dụng bất đẳng thức Cauchy cho $m + pn$ số không âm trong đó có $m$ số $\dfrac{pn}{m}a$ và $pn$ số $b - a$:

$$\underbrace{\left(\frac{pn}{m}a\right)\left(\frac{pn}{m}a\right)\dots\left(\frac{pn}{m}a\right)}_{m} \times \underbrace{(b - a)(b - a)\dots(b - a)}_{pn}$$

$$\le \left(\frac{\overbrace{\left(\frac{pn}{m}a\right) + \left(\frac{pn}{m}a\right) + \dots + \left(\frac{pn}{m}a\right)}^{m} + \overbrace{(b - a) + (b - a) + \dots + (b - a)}^{pn}}{m + pn}\right)^{m + pn}$$

$$= \left(\frac{pna + pn(b - a)}{m + pn}\right)^{m + pn} = \left(\frac{pnb}{m + pn}\right)^{m + pn}.$$

$$\Rightarrow A^n \le \left(\frac{m}{pn}\right)^m \left(\frac{bpn}{m + pn}\right)^{m + pn}$$

$$\Rightarrow A \le \sqrt[n]{\left(\frac{m}{pn}\right)^m \left(\frac{bpn}{m + pn}\right)^{m + pn}} = \left(\frac{m}{n}\right)^{\frac{m}{n}} p^p \left(\frac{b}{\dfrac{m}{n} + p}\right)^{\frac{m}{n} + p}.$$

Dấu "$=$" xảy ra khi:

$$\frac{pn}{m}a = b - a \Leftrightarrow \frac{pn}{m}x^n = b - x^n \Leftrightarrow x^n\left(\frac{pn}{m} + 1\right) = b \Leftrightarrow x^n = \frac{bm}{m + pn} \Leftrightarrow x = \sqrt[n]{\frac{bm}{m + pn}}.$$

## II. Bài tập vận dụng

### Bài toán 1
Tìm giá trị lớn nhất của $A = x^3 (2 - x)^5$, $0 \le x \le 2$.

**Lời giải.** Với $0 \le x \le 2$: $x \ge 0$, $2 - x \ge 0$, áp dụng bất đẳng thức $(*)$ cho biểu thức $x^3(2 - x)^5$ với $m = 3, n = 1, p = 5, b = 2$, ta có:

$$A = x^3(2 - x)^5 \le \left(\frac{3}{1}\right)^3 \cdot 5^5 \cdot \left(\frac{2}{3 + 5}\right)^8 = \frac{5^5 \cdot 3^3}{4^8}.$$

Dấu "$=$" xảy ra khi: $x = \dfrac{2 \cdot 3}{3 + 5 \cdot 1} = \dfrac{3}{4}$.

### Bài toán 2
Tìm giá trị lớn nhất của $P = x(5 - 2x)^3$, $0 \le x \le \dfrac{5}{2}$.

**Lời giải.** Với $0 \le x \le \dfrac{5}{2}$ thì $x \ge 0$, $5 - 2x \ge 0$. Ta có:

$$P = x(5 - 2x)^3 = \frac{1}{2}(2x)(5 - 2x)^3 = \frac{1}{2}a(5 - a)^3 \quad (\text{với } a = 2x, 0 \le a \le 5).$$

Áp dụng BĐT $(*)$ cho $a(5 - a)^3$ với $m = 1, n = 1, p = 3, b = 5$:

$$P = \frac{1}{2}a(5 - a)^3 \le \frac{1}{2}\left(\frac{1}{1}\right)^1 \cdot 3^3 \cdot \left(\frac{5}{\dfrac{1}{1} + 3}\right)^{\frac{1}{1} + 3} = \frac{3^3 \cdot 5^4}{2 \cdot 4^4} = \frac{16875}{512}.$$

Dấu "$=$" xảy ra khi: $a = \dfrac{5}{4} \Leftrightarrow x = \dfrac{5}{8}$.

### Bài toán 3
Tìm giá trị lớn nhất của $P = x\sqrt{1 - x}$.

**Lời giải.** ĐK: $x \le 1$.

- Nếu $x \le 0 \Rightarrow x\sqrt{1 - x} \le 0 \Rightarrow P \le 0$ $(1)$.
- Nếu $0 < x \le 1 \Rightarrow P = x\sqrt{1 - x} \ge 0$. Khi đó bình phương hai vế: $P^2 = x^2(1 - x)$.

Áp dụng bất đẳng thức $(*)$ cho biểu thức $x^2(1 - x)$ có $m = 2, n = 1, p = 1, b = 1$:

$$P^2 = x^2(1 - x) \le \left(\frac{2}{1}\right)^2 \cdot 1^1 \cdot \left(\frac{1}{\dfrac{2}{1} + 1}\right)^{2 + 1} = \frac{4}{27} \Rightarrow P \le \frac{2}{3\sqrt{3}}.$$

Dấu "$=$" xảy ra khi: $x = \dfrac{2}{3}$ $(2)$.

Từ $(1)$ và $(2)$: GTLN của $P$ là $\dfrac{2}{3\sqrt{3}}$ khi $x = \dfrac{2}{3}$.

**Nhận xét.** Việc áp dụng bất đẳng thức $(*)$ còn giúp ta nhanh chóng tìm được cực trị của một số bài toán hình học có yếu tố diện tích. Ta tìm hiểu một bài toán điển hình cho dạng toán này:

### Bài toán 4
Cho $\triangle ABC$ vuông tại $A$, $BC = 2a$. Đường cao $AH$, tìm vị trí điểm $H$ để diện tích $\triangle AHC$ lớn nhất.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/479/figures/hinh-01-bai-4-thcs.svg' | relative_url }}" alt="Tam giác ABC vuông tại A, đường cao AH">
  <figcaption>Minh họa Bài toán 4: Tam giác $ABC$ vuông tại $A$, đường cao $AH$</figcaption>
</figure>

**Lời giải.** Đặt $HC = x$, $0 < x < 2a \Rightarrow HB = 2a - x$. Ta có: $AH = \sqrt{x(2a - x)}$.

$$S_{AHC} = \frac{1}{2}AH \cdot HC = \frac{1}{2}x\sqrt{x(2a - x)} \text{ (đvdt)}.$$

$S_{AHC}$ lớn nhất $\Leftrightarrow x\sqrt{x(2a - x)}$ lớn nhất $\Leftrightarrow x^3(2a - x)$ lớn nhất.

Vì $0 < x < 2a$ nên $x, 2a - x$ đều là những số dương. Áp dụng bất đẳng thức $(*)$ cho biểu thức $x^3(2a - x)$ có $m = 3, n = 1, p = 1, b = 2a$:

$$x^3(2a - x) \le \left(\frac{3}{1}\right)^3 \cdot 1^1 \cdot \left(\frac{2a}{3 + 1}\right)^4 = \frac{27a^4}{16}.$$

Dấu "$=$" xảy ra khi $x = \dfrac{3a}{2}$.

Vậy GTLN của $S_{AHC}$ là $\dfrac{3\sqrt{3}a^2}{8}$ (đvdt) khi $H$ là điểm trên cạnh $BC$ thỏa mãn $HC = \dfrac{3a}{2} = \dfrac{3}{4}BC$.

### Bài toán 5
Cho $0 < x, y, z < \sqrt{6}$ và $x + y + z = 3\sqrt{3}$. Tìm GTNN của biểu thức:

$$P = \frac{1}{\sqrt{6 - x^2}} + \frac{1}{\sqrt{6 - y^2}} + \frac{1}{\sqrt{6 - z^2}}.$$

**Phân tích.** Để sử dụng được bất đẳng thức $(*)$ ta biến đổi như sau:

$$P = \frac{1}{\sqrt{6 - x^2}} + \frac{1}{\sqrt{6 - y^2}} + \frac{1}{\sqrt{6 - z^2}} = \frac{x^s}{\sqrt{x^{2s}(6 - x^2)}} + \frac{y^s}{\sqrt{y^{2s}(6 - y^2)}} + \frac{z^s}{\sqrt{z^{2s}(6 - z^2)}}, \; s \in \mathbb{N}^*.$$

Với ý tưởng đơn giản các mẫu ta tìm GTLN của: $x^{2s}(6 - x^2)$, $y^{2s}(6 - y^2)$, $z^{2s}(6 - z^2)$.

Vì $0 < x, y, z < \sqrt{6} \Rightarrow x, y, z, 6 - x^2, 6 - y^2, 6 - z^2$ là các số dương.

Áp dụng BĐT $(*)$ cho biểu thức $x^{2s}(6 - x^2)$ với $m = 2s, n = 2, p = 1, b = 6$:

$$x^{2s}(6 - x^2) \le \left(\frac{2s}{2}\right)^s \cdot 1^1 \cdot \left(\frac{6}{s + 1}\right)^{s + 1} = s^s \cdot \left(\frac{6}{s + 1}\right)^{s + 1}.$$

Tương tự:

$$y^{2s}(6 - y^2) \le s^s \cdot \left(\frac{6}{s + 1}\right)^{s + 1}, \quad z^{2s}(6 - z^2) \le s^s \cdot \left(\frac{6}{s + 1}\right)^{s + 1}.$$

Dấu "$=$" xảy ra khi $x = y = z = \sqrt{\dfrac{2s \cdot 6}{2s + 1 \cdot 2}} = \sqrt{\dfrac{6s}{s + 1}}$.

Vì $0 < x, y, z < \sqrt{6}$, $x + y + z = 3\sqrt{3}$ nên ta chọn $s \in \mathbb{N}^*$ sao cho:

$$0 < \sqrt{\frac{6s}{s + 1}} < \sqrt{6}, \quad \sqrt{\frac{6s}{s + 1}} = \sqrt{3} \Rightarrow s = 1.$$

**Lời giải.** Với $0 < x, y, z < \sqrt{6} \Rightarrow x, y, z, 6 - x^2, 6 - y^2, 6 - z^2$ là các số dương.

$$P = \frac{1}{\sqrt{6 - x^2}} + \frac{1}{\sqrt{6 - y^2}} + \frac{1}{\sqrt{6 - z^2}} = \frac{x}{\sqrt{x^2(6 - x^2)}} + \frac{y}{\sqrt{y^2(6 - y^2)}} + \frac{z}{\sqrt{z^2(6 - z^2)}}.$$

Ta tìm GTLN của các mẫu $x^2(6 - x^2)$, $y^2(6 - y^2)$, $z^2(6 - z^2)$, $0 < x, y, z < \sqrt{6}$.

Áp dụng bất đẳng thức $(*)$ cho biểu thức $x^2(6 - x^2)$ với $b = 6, m = 2, n = 2, p = 1$:

$$x^2(6 - x^2) \le 9 \Rightarrow \sqrt{x^2(6 - x^2)} \le 3 \Rightarrow \frac{x}{\sqrt{x^2(6 - x^2)}} \ge \frac{x}{3}.$$

Tương tự: $\dfrac{y}{\sqrt{y^2(6 - y^2)}} \ge \dfrac{y}{3}$, $\dfrac{z}{\sqrt{z^2(6 - z^2)}} \ge \dfrac{z}{3}$. Suy ra:

$$P = \frac{1}{\sqrt{6 - x^2}} + \frac{1}{\sqrt{6 - y^2}} + \frac{1}{\sqrt{6 - z^2}} \ge \frac{x + y + z}{3} = \frac{3\sqrt{3}}{3} = \sqrt{3}.$$

Dấu "$=$" xảy ra khi $x = y = z = \sqrt{3}$. Vậy GTNN của $P$ là $\sqrt{3}$ khi $x = y = z = \sqrt{3}$.

### Bài toán 6
Cho $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$. Tìm GTNN của:

$$P = \frac{a}{1 - a^2} + \frac{b}{1 - b^2} + \frac{c}{1 - c^2}.$$

**Phân tích.** Để sử dụng được bất đẳng thức $(*)$ ta biến đổi như sau:

$$P = \frac{a}{1 - a^2} + \frac{b}{1 - b^2} + \frac{c}{1 - c^2} = \frac{a^{s+1}}{a^s(1 - a^2)} + \frac{b^{s+1}}{b^s(1 - b^2)} + \frac{c^{s+1}}{c^s(1 - c^2)}, \; s \in \mathbb{N}^*.$$

Vì $a, b, c > 0$ thỏa mãn $a^2 + b^2 + c^2 = 1$ nên $0 < a, b, c < 1 \Rightarrow a, b, c, 1 - a^2, 1 - b^2, 1 - c^2$ là các số dương. Ta tìm GTLN để đơn giản các mẫu $a^s(1 - a^2)$, $b^s(1 - b^2)$, $c^s(1 - c^2)$.

Áp dụng bất đẳng thức $(*)$ cho biểu thức $a^s(1 - a^2)$ với $m = s, n = 2, p = 1, b = 1$:

$$a^s(1 - a^2) \le \left(\frac{s}{2}\right)^{\frac{s}{2}} \cdot 1^1 \cdot \left(\frac{1}{\dfrac{s}{2} + 1}\right)^{\frac{s}{2} + 1} = \left(\frac{s}{2}\right)^{\frac{s}{2}} \cdot \left(\frac{2}{s + 2}\right)^{\frac{s}{2} + 1}.$$

Tương tự cho $b^s(1 - b^2)$ và $c^s(1 - c^2)$. Dấu "$=$" xảy ra khi $a = b = c = \sqrt{\dfrac{s}{s + 2}}$.

Vì $0 < a, b, c < 1$, $a^2 + b^2 + c^2 = 1$ nên ta chọn $s$:

$$0 < \sqrt{\frac{s}{s + 2}} < 1 \quad \text{và} \quad 3\left(\sqrt{\frac{s}{s + 2}}\right)^2 = 1 \Rightarrow \frac{3s}{s + 2} = 1, \; s \in \mathbb{N}^* \Rightarrow s = 1.$$

**Lời giải.**

$$P = \frac{a}{1 - a^2} + \frac{b}{1 - b^2} + \frac{c}{1 - c^2} = \frac{a^2}{a(1 - a^2)} + \frac{b^2}{b(1 - b^2)} + \frac{c^2}{c(1 - c^2)}.$$

Từ BĐT $(*)$: $a(1 - a^2) \le \dfrac{2}{3\sqrt{3}}$, $b(1 - b^2) \le \dfrac{2}{3\sqrt{3}}$, $c(1 - c^2) \le \dfrac{2}{3\sqrt{3}}$.

$$\Rightarrow P = \frac{a^2}{a(1 - a^2)} + \frac{b^2}{b(1 - b^2)} + \frac{c^2}{c(1 - c^2)} \ge \frac{3\sqrt{3}}{2}(a^2 + b^2 + c^2) = \frac{3\sqrt{3}}{2} \quad (\text{do } a^2 + b^2 + c^2 = 1).$$

Dấu "$=$" xảy ra khi $a = b = c = \dfrac{1}{\sqrt{3}}$. Vậy GTNN của $P$ là $\dfrac{3\sqrt{3}}{2}$ khi $a = b = c = \dfrac{1}{\sqrt{3}}$.

### Bài toán 7
Cho $a, b, c \in [0; 1]$. Chứng minh rằng:

$$\frac{1}{2 - a} + \frac{1}{2 - b} + \frac{1}{2 - c} \ge 3abc.$$

**Phân tích.** Xét $a, b, c \in (0; 1]$. Để sử dụng được bất đẳng thức $(*)$ ta biến đổi như sau:

$$VT = \frac{1}{2 - a} + \frac{1}{2 - b} + \frac{1}{2 - c} = \frac{a^s}{a^s(2 - a)} + \frac{b^s}{b^s(2 - b)} + \frac{c^s}{c^s(2 - c)}, \; s \in \mathbb{N}^*.$$

Ta tìm GTLN của các mẫu $a^s(2 - a), b^s(2 - b), c^s(2 - c)$. Vì $a, b, c \in (0; 1] \Rightarrow a, b, c, 2 - a, 2 - b, 2 - c$ là các số dương. Áp dụng BĐT $(*)$ cho biểu thức $a^s(2 - a)$ với $m = s, n = 1, p = 1, b = 2$:

$$a^s(2 - a) \le \left(\frac{s}{1}\right)^s \cdot 1^1 \cdot \left(\frac{2}{s + 1}\right)^{s + 1} = s^s \cdot \left(\frac{2}{s + 1}\right)^{s + 1}.$$

Tương tự cho $b^s(2 - b)$ và $c^s(2 - c)$. Dấu "$=$" xảy ra khi $a = b = c = \dfrac{2s}{s + 1}$. Vì $a, b, c \in (0; 1]$ nên ta chọn $s \in \mathbb{N}^*$ sao cho $\dfrac{2s}{s + 1} \in (0; 1] \Rightarrow s = 1$.

**Lời giải.** Dễ thấy nếu một trong 3 số $a, b, c$ bằng $0$ thì BĐT đúng. Xét $a, b, c \in (0; 1]$.

$$VT = \frac{1}{2 - a} + \frac{1}{2 - b} + \frac{1}{2 - c} = \frac{a}{a(2 - a)} + \frac{b}{b(2 - b)} + \frac{c}{c(2 - c)}.$$

Áp dụng BĐT $(*)$: $a(2 - a) \le 1$, $b(2 - b) \le 1$, $c(2 - c) \le 1$.

$$\Rightarrow VT = \frac{a}{a(2 - a)} + \frac{b}{b(2 - b)} + \frac{c}{c(2 - c)} \ge a + b + c \ge 3\sqrt[3]{abc}.$$

Do $a, b, c \in (0; 1] \Rightarrow \sqrt[3]{abc} \ge abc \Rightarrow 3\sqrt[3]{abc} \ge 3abc$.

$$\Rightarrow \frac{1}{2 - a} + \frac{1}{2 - b} + \frac{1}{2 - c} \ge 3abc \quad (\text{đpcm}).$$

Bằng cách vận dụng bất đẳng thức $(*)$ giúp ta tìm được lời giải một số bài toán tìm cực trị tích. Mong bạn đọc tiếp tục tìm thêm các ứng dụng thú vị khác từ bất đẳng thức $(*)$.

## Bài tập

1. Cho $a, b, c$ là ba cạnh tam giác có chu vi bằng $2$. Tìm giá trị lớn nhất của biểu thức:
   $$P = a(2 - a)^3 + b(2 - b)^3 + 2c - c^2.$$
2. Tìm $m$ để phương trình $x^7 - 16x^3 + m = 0$ có nghiệm $x$ thỏa mãn $0 \le x < 2$.
3. Cho $x$ thỏa mãn $x^2 + x < 0$. Tìm GTNN của biểu thức $(x^2 + x)[(x + 1)^2 + x + 2]$.
